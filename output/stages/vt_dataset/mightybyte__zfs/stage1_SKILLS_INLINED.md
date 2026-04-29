---
name: zfs
description: "ZFS filesystem administration, pool management, dataset configuration, snapshots, replication, encryption, performance tuning, and troubleshooting on OpenZFS (Linux and macOS). Use when the user asks to: create or manage ZFS pools, configure ZFS datasets and properties, set up snapshots or replication (zfs send/recv), tune ZFS performance (ARC, recordsize, compression, special vdevs), troubleshoot degraded/faulted pools or scrub errors, set up ZFS encryption, plan storage architecture with ZFS, or any other ZFS/zpool/zfs administration task."
---

# ZFS Administration

## Critical: No File-Backed Pools in Production

**NEVER recommend file-backed (loopback) pools for production use.** LLMs commonly default to `truncate -s 10G /tmp/disk.img` + `zpool create tank /tmp/disk.img` because it is easy to demonstrate. This forfeits ZFS self-healing, I/O performance, and write reliability.

File-backed pools are acceptable ONLY for learning or CI testing. When not explicitly in a testing context, always use real block devices:

```bash
# Linux — always use /dev/disk/by-id/ for stable names
zpool create tank mirror \
  /dev/disk/by-id/scsi-SATA_WDC_WD40EFRX_WD-WCC4E1234567 \
  /dev/disk/by-id/scsi-SATA_WDC_WD40EFRX_WD-WCC4E7654321

# macOS
zpool create tank mirror /dev/disk2 /dev/disk3
```

If the user explicitly asks for a test/demo setup, file-backed pools are fine — but add a comment noting it is not for production.

## Pool Management

### Create Pools

Always specify `ashift=12` (or `13` for some NVMe) to match physical sector size:

```bash
# Mirror (2-disk, 50% usable, best performance)
zpool create -o ashift=12 tank mirror /dev/disk/by-id/disk1 /dev/disk/by-id/disk2

# raidz2 (minimum recommended for production data)
zpool create -o ashift=12 tank raidz2 \
  /dev/disk/by-id/disk{1..6}

# Multiple vdevs (better performance than single wide vdev)
zpool create -o ashift=12 tank \
  mirror /dev/disk/by-id/disk1 /dev/disk/by-id/disk2 \
  mirror /dev/disk/by-id/disk3 /dev/disk/by-id/disk4
```

### Expand and Modify

```bash
# Add vdev (cannot be undone — plan carefully)
zpool add tank mirror /dev/disk/by-id/new1 /dev/disk/by-id/new2

# Replace disk (starts resilver)
zpool replace tank /dev/disk/by-id/old /dev/disk/by-id/new

# Add cache (L2ARC), log (SLOG), or special vdev
zpool add tank cache /dev/disk/by-id/nvme-cache
zpool add tank log mirror /dev/disk/by-id/nvme-log1 /dev/disk/by-id/nvme-log2
zpool add tank special mirror /dev/disk/by-id/nvme-special1 /dev/disk/by-id/nvme-special2
```

## Dataset Management

### Create with Recommended Defaults

```bash
# Always set compression. Inherit from parent when possible.
zfs set compression=lz4 tank
zfs set atime=off tank
zfs set xattr=sa tank          # Linux only — faster extended attributes

# Create dataset hierarchy
zfs create tank/data
zfs create -o recordsize=8K tank/data/postgres
zfs create -o recordsize=1M tank/data/media
zfs create -o recordsize=1M tank/data/backups
```

### Encryption

```bash
# Create encrypted dataset (cannot encrypt existing data)
zfs create -o encryption=aes-256-gcm -o keyformat=passphrase tank/secure

# Key from file (for automation)
zfs create -o encryption=aes-256-gcm -o keyformat=raw \
  -o keylocation=file:///etc/zfs/keys/tank-secure.key tank/secure

# Load/unload keys
zfs load-key tank/secure
zfs unload-key tank/secure
```

## Snapshots

```bash
# Create
zfs snapshot tank/data@daily_$(date +%Y-%m-%d)
zfs snapshot -r tank@daily_$(date +%Y-%m-%d)   # recursive

# List
zfs list -t snapshot -o name,used,refer -s creation

# Access (read-only, no mount needed)
ls /tank/data/.zfs/snapshot/daily_2024-01-15/

# Rollback
zfs rollback tank/data@daily_2024-01-15

# Destroy
zfs destroy tank/data@old-snapshot
```

## Health Check

Run the bundled health check script for a quick pool summary:

```bash
bash scripts/zfs_health_check.sh           # all pools
bash scripts/zfs_health_check.sh tank       # specific pool
```

Reports pool state, capacity warnings (>80%), device errors, scrub status, and flags file-backed vdevs.

## Reference Files

Consult these for detailed guidance on specific topics:

- **[properties.md](references/properties.md)** — Complete ZFS property reference (pool, dataset, compression, encryption). Read when setting or recommending property values.
- **[workload-tuning.md](references/workload-tuning.md)** — Recordsize, compression, dedup, ARC, SLOG, L2ARC, special vdev, and pool layout recommendations by workload. Read when tuning performance or planning pool topology. Includes production vs testing warnings.
- **[replication.md](references/replication.md)** — Snapshots, zfs send/recv, remote replication over SSH, encrypted send, syncoid/sanoid automation, and production distributed replication patterns. Read when setting up backups or replication.
- **[troubleshooting.md](references/troubleshooting.md)** — Degraded pool recovery, scrub errors, data corruption, performance diagnostics, import/export problems, and common mistakes. Read when diagnosing or fixing issues.
- **[platform-notes.md](references/platform-notes.md)** — Linux vs macOS differences: installation, device naming, kernel integration, mount behavior, and platform-specific caveats. Read when the user is on macOS or when platform differences matter.

## [Additional Markdown]

### references/platform-notes.md

# ZFS Platform Notes: Linux vs macOS

## Table of Contents
- [Feature Parity Summary](#feature-parity-summary)
- [Installation](#installation)
- [Device Naming](#device-naming)
- [Kernel Integration](#kernel-integration)
- [Key Behavioral Differences](#key-behavioral-differences)
- [macOS-Specific Caveats](#macos-specific-caveats)
- [Linux-Specific Notes](#linux-specific-notes)

## Feature Parity Summary

Both Linux and macOS run OpenZFS, but Linux is the primary development target and gets features first.

| Feature | Linux | macOS |
|---------|-------|-------|
| Core ZFS (pools, datasets, snapshots) | Full | Full |
| Encryption (native) | Full | Full |
| zfs send/recv | Full | Full |
| Block cloning (OpenZFS 2.2+) | Yes | Depends on version |
| dRAID | Yes | Limited |
| Kernel module | DKMS/kmod | kext (kernel extension) |
| TRIM/autotrim | Full | Check version support |
| Hibernation/suspend | Requires care | Not supported with ZFS root |
| Root-on-ZFS | Supported | Not supported |

## Installation

### Linux (Ubuntu/Debian)

```bash
apt install zfsutils-linux

# Verify
zfs version
modinfo zfs | grep version
```

### Linux (RHEL/Fedora)

```bash
# Add ZFS repo
dnf install https://zfsonlinux.org/epel/zfs-release-2-3.el9.noarch.rpm
dnf install zfs

# Load module
modprobe zfs
```

### macOS

Install via Homebrew (OpenZFS on OS X):
```bash
brew install --cask openzfs
```

Or download from https://openzfsonosx.org

**Note**: macOS kernel extensions require security approval in System Preferences > Security & Privacy after installation. On Apple Silicon, may require reduced security mode.

## Device Naming

### Linux

```bash
# ALWAYS use persistent names for production pools
# /dev/disk/by-id/    — most stable, includes serial numbers
# /dev/disk/by-path/  — stable by controller/port
# /dev/disk/by-uuid/  — partition UUID (less useful for ZFS)

# Example
zpool create tank mirror \
  /dev/disk/by-id/scsi-SATA_WDC_WD40EFRX_WD-WCC4E1234567 \
  /dev/disk/by-id/scsi-SATA_WDC_WD40EFRX_WD-WCC4E7654321

# AVOID /dev/sdX — letters can change between reboots
```

### macOS

```bash
# List disks
diskutil list

# Use /dev/diskN (whole disk) or /dev/diskNsP (partition)
zpool create tank mirror /dev/disk2 /dev/disk3

# Device names are generally stable on macOS but can change
# if USB/Thunderbolt devices are reconnected in different ports
```

## Kernel Integration

### Linux

- ZFS is a kernel module (DKMS or pre-built kmod)
- Automatically loads on boot if pools exist
- Must rebuild module on kernel updates (DKMS handles automatically)
- ARC tuning via `/sys/module/zfs/parameters/` and `/etc/modprobe.d/zfs.conf`

```bash
# Check module parameters
cat /sys/module/zfs/parameters/zfs_arc_max

# Persist parameters
echo 'options zfs zfs_arc_max=34359738368' > /etc/modprobe.d/zfs.conf
```

### macOS

- ZFS is a kernel extension (kext) — requires security approval
- Apple Silicon Macs may need reduced security boot policy
- macOS updates can break the kext — check compatibility before OS updates
- ARC tuning via sysctl:

```bash
# Check ARC size
sysctl kstat.zfs.misc.arcstats.size

# Set max ARC (not persistent — add to startup script)
sudo sysctl -w kstat.zfs.misc.arcstats.c_max=8589934592
```

## Key Behavioral Differences

### Extended Attributes

```bash
# Linux: use system attribute mode for best performance
zfs set xattr=sa tank/data

# macOS: xattr=sa may not be supported or behave differently
# Default xattr=on is typically fine
```

### Mount Behavior

```bash
# Linux: ZFS mounts datasets automatically at boot via zfs-mount.service
systemctl enable zfs-mount.service
systemctl enable zfs-import-cache.service

# macOS: ZFS mounts via LaunchDaemon, generally automatic
# Check: launchctl list | grep zfs
```

### Case Sensitivity

```bash
# Linux: default is case-sensitive (matches ext4/xfs behavior)
zfs create -o casesensitivity=sensitive tank/data

# macOS: HFS+/APFS is case-insensitive by default
# For compatibility with macOS apps, consider:
zfs create -o casesensitivity=insensitive tank/data
# But: case-insensitive cannot be changed after creation
```

### ACL Support

```bash
# Linux: POSIX ACLs and NFSv4 ACLs supported
zfs set acltype=posixacl tank/data  # Most common on Linux

# macOS: NFSv4 ACLs
zfs set acltype=nfsv4 tank/data
```

## macOS-Specific Caveats

1. **No root-on-ZFS**: macOS must boot from APFS. ZFS is for additional data volumes only.
2. **OS updates may break ZFS**: Always check OpenZFS macOS compatibility before major macOS updates.
3. **Apple Silicon considerations**: Kernel extension loading is more restricted. May need to allow in recovery mode.
4. **Spotlight indexing**: Disable on ZFS volumes to avoid performance issues:
   ```bash
   mdutil -i off /Volumes/tank
   ```
5. **Time Machine**: ZFS is not natively supported as a Time Machine target. Use ZFS snapshots instead.
6. **Sleep/wake**: Pools on external drives may not survive sleep/wake cycles cleanly. Export before sleep or disable sleep.
7. **Fusion Drive conflicts**: Do not mix ZFS with Apple Fusion Drive configurations.

## Linux-Specific Notes

1. **DKMS rebuilds**: Kernel updates trigger automatic DKMS rebuild. If it fails, ZFS won't load after reboot. Pin kernel or verify DKMS success.
2. **systemd integration**: Use `zfs-import-cache.service` and `zfs-mount.service` for proper boot ordering.
3. **Swap on ZFS**: Possible via zvol but not recommended. Deadlock risk under memory pressure. Use a dedicated partition.
4. **Docker on ZFS**: Docker has a native ZFS storage driver. Set in `/etc/docker/daemon.json`:
   ```json
   { "storage-driver": "zfs" }
   ```
5. **Proxmox/LXC**: Native ZFS support for VM storage and container datasets.
6. **NFS export**: Export ZFS datasets directly:
   ```bash
   zfs set sharenfs="rw=@10.0.0.0/24,no_root_squash" tank/shared
   ```

### references/properties.md

# ZFS Property Reference

## Table of Contents
- [Pool Properties](#pool-properties)
- [Dataset Properties (Commonly Tuned)](#dataset-properties-commonly-tuned)
- [Compression Algorithms](#compression-algorithms)
- [Property Inheritance](#property-inheritance)

## Pool Properties

### Creation-Time (Immutable)

| Property | Values | Notes |
|----------|--------|-------|
| `ashift` | 9-16 (default: 0=auto) | Set to match physical sector size. Use `12` for 4K drives (most modern drives), `13` for 8K (some NVMe). Cannot be changed after pool creation. When in doubt, use `12`. |
| `feature@*` | `enabled`/`disabled` | Pool feature flags. Enable at creation for new features; cannot be disabled once active. |

### Runtime (Mutable)

| Property | Values | Notes |
|----------|--------|-------|
| `autoexpand` | `on`/`off` | Auto-expand pool when larger disks replace smaller ones. |
| `autoreplace` | `on`/`off` | Auto-replace failed disks if new disk appears at same path. |
| `autotrim` | `on`/`off` | Enable continuous TRIM for SSDs. Recommended `on` for SSD/NVMe pools. |
| `cachefile` | path/`none` | Location of pool cache file. Use `none` for pools that should not auto-import. |
| `failmode` | `wait`/`continue`/`panic` | Behavior on unrecoverable I/O failure. `wait` is safest for data integrity. |
| `listsnapshots` | `on`/`off` | Show snapshots in `zfs list` by default. |
| `multihost` | `on`/`off` | Multihost protection (requires hostid). Use for shared storage. |

## Dataset Properties (Commonly Tuned)

### Storage Behavior

| Property | Values | Default | Notes |
|----------|--------|---------|-------|
| `recordsize` | 4K-16M | `128K` | Match to workload I/O size. See workload-tuning.md for guidance. |
| `compression` | see below | `off` | Almost always set to `lz4` or `zstd`. There is virtually no reason to leave compression off. |
| `dedup` | `on`/`off`/`verify`/`skein`/`sha512` | `off` | Requires ~5GB RAM per 1TB of data. Rarely recommended — see workload-tuning.md. |
| `copies` | 1-3 | `1` | Store N copies of each block. Does NOT replace redundant vdevs. |
| `quota` | size/`none` | `none` | Hard limit on dataset + descendants space usage. |
| `reservation` | size/`none` | `none` | Guaranteed space allocation from pool. |
| `refquota` | size/`none` | `none` | Hard limit on dataset only (excludes snapshots/descendants). |
| `refreservation` | size/`none` | `none` | Guaranteed space for dataset only. |
| `volblocksize` | 4K-128K | `16K` | Block size for zvols. Set at creation, immutable. |

### Access & Mounting

| Property | Values | Default | Notes |
|----------|--------|---------|-------|
| `mountpoint` | path/`none`/`legacy` | inherited | Where dataset mounts. `legacy` for /etc/fstab management. |
| `canmount` | `on`/`off`/`noauto` | `on` | Whether dataset can be mounted. `noauto` = manual mount only. |
| `readonly` | `on`/`off` | `off` | Prevent writes to dataset. |
| `atime` | `on`/`off` | `on` | Track file access times. Set `off` for performance on most workloads. |
| `relatime` | `on`/`off` | `off` | Only update atime if mtime/ctime changed or atime > 24h old. Good compromise. |
| `xattr` | `on`/`off`/`sa` | `on` | Extended attributes. `sa` (system attribute) is faster on Linux. |
| `dnodesize` | `legacy`/`auto`/`1k`-`16k` | `legacy` | Larger dnodes improve metadata-heavy workloads. `auto` recommended if pool feature is enabled. |

### Snapshots & Replication

| Property | Values | Default | Notes |
|----------|--------|---------|-------|
| `snapdir` | `visible`/`hidden` | `hidden` | Whether `.zfs/snapshot` is visible in directory listings. |
| `sync` | `standard`/`always`/`disabled` | `standard` | `disabled` risks data loss on power failure. Never use in production. |

### Encryption

| Property | Values | Default | Notes |
|----------|--------|---------|-------|
| `encryption` | `off`/`aes-256-ccm`/`aes-256-gcm` | `off` | Set at creation. `aes-256-gcm` recommended. Cannot encrypt existing dataset. |
| `keyformat` | `passphrase`/`raw`/`hex` | - | Key format for encrypted datasets. |
| `keylocation` | `prompt`/`file:///path` | `prompt` | Where to find the encryption key. |
| `pbkdf2iters` | integer | `350000` | PBKDF2 iterations for passphrase-based keys. Higher = slower brute force. |

## Compression Algorithms

| Algorithm | Speed | Ratio | When to Use |
|-----------|-------|-------|-------------|
| `lz4` | Fastest | Good | **Default recommendation.** Negligible CPU cost, good compression. |
| `zstd` | Fast | Better | Good for general use when slightly more CPU is acceptable. |
| `zstd-N` (1-19) | Varies | Varies | `zstd-3` is a good balance. Higher N = slower but better ratio. |
| `gzip-N` (1-9) | Slow | Best | Legacy. Prefer `zstd` for similar ratios with better speed. |
| `lzjb` | Fast | Poor | Legacy. Use `lz4` instead. |
| `zle` | Fastest | Minimal | Only compresses runs of zeros. Niche use. |

## Property Inheritance

ZFS properties inherit from parent to child datasets unless explicitly set:

```
tank                    compression=lz4    (set locally)
  tank/data             compression=lz4    (inherited from tank)
    tank/data/db        compression=zstd   (set locally, overrides)
    tank/data/logs      compression=lz4    (inherited from tank)
```

Check inheritance with:
```bash
zfs get -s local,inherited compression tank/data/db
```

Reset to inherited value:
```bash
zfs inherit compression tank/data/logs
```

### references/replication.md

# ZFS Replication Guide

## Table of Contents
- [Snapshot Fundamentals](#snapshot-fundamentals)
- [Local Snapshot Management](#local-snapshot-management)
- [zfs send/recv Basics](#zfs-sendrecv-basics)
- [Remote Replication over SSH](#remote-replication-over-ssh)
- [Incremental Replication](#incremental-replication)
- [Encrypted Send](#encrypted-send)
- [Automated Replication](#automated-replication)
- [Production Distributed Replication](#production-distributed-replication)
- [Snapshot Rotation Policies](#snapshot-rotation-policies)

## Snapshot Fundamentals

Snapshots are instant, zero-cost at creation, and grow only as data changes.

```bash
# Create a snapshot
zfs snapshot tank/data@2024-01-15_daily

# Create recursive snapshot (all child datasets)
zfs snapshot -r tank@2024-01-15_daily

# List snapshots
zfs list -t snapshot -o name,used,refer -s creation

# Access snapshot contents (read-only)
ls /tank/data/.zfs/snapshot/2024-01-15_daily/

# Rollback to snapshot (destroys changes since snapshot)
zfs rollback tank/data@2024-01-15_daily

# Rollback to non-latest snapshot (destroys intermediate snapshots)
zfs rollback -r tank/data@2024-01-10_daily
```

## Local Snapshot Management

```bash
# Clone a snapshot (writable copy, shares blocks via CoW)
zfs clone tank/data@snap1 tank/data-clone

# Promote clone to independent dataset (swap parent/child relationship)
zfs promote tank/data-clone

# Diff between snapshots
zfs diff tank/data@snap1 tank/data@snap2

# Destroy a snapshot
zfs destroy tank/data@old-snap

# Destroy range of snapshots
zfs destroy tank/data@snap1%snap5
```

## zfs send/recv Basics

```bash
# Full send to a file (backup)
zfs send tank/data@snap1 > /backup/data-snap1.zfs

# Full send to another local pool
zfs send tank/data@snap1 | zfs recv backup/data

# Send with properties preserved
zfs send -p tank/data@snap1 | zfs recv backup/data

# Send recursively (all child datasets and their snapshots)
zfs send -R tank@snap1 | zfs recv -d backup/tank

# Receive with force (overwrite existing dataset)
zfs send tank/data@snap1 | zfs recv -F backup/data
```

### Send Flags

| Flag | Purpose |
|------|---------|
| `-p` | Send properties (compression, quota, etc.) |
| `-R` | Recursive: send all descendants and snapshots |
| `-c` | Send compressed (keep blocks in compressed form) |
| `-w` | Raw send (preserves encryption — required for encrypted datasets) |
| `-L` | Allow large blocks (>128K recordsize) |
| `-e` | Generate more compact stream |
| `-v` | Verbose: show progress |
| `-n` | Dry run: estimate stream size |
| `-i` | Incremental from snapshot |
| `-I` | Incremental with all intermediate snapshots |

## Remote Replication over SSH

```bash
# Send to remote host
zfs send tank/data@snap1 | ssh user@remote zfs recv backup/data

# With compression in transit (if not using -c flag)
zfs send tank/data@snap1 | ssh -c aes128-gcm@openssh.com user@remote zfs recv backup/data

# With progress monitoring (pv)
zfs send -v tank/data@snap1 | pv | ssh user@remote zfs recv backup/data

# With mbuffer for network buffering (reduces stalls)
zfs send tank/data@snap1 | mbuffer -s 128k -m 1G | ssh user@remote "mbuffer -s 128k -m 1G | zfs recv backup/data"
```

### SSH Optimization for Replication

```bash
# ~/.ssh/config for replication host
Host zfs-backup
    HostName backup.example.com
    User zfsrepl
    Compression no           # ZFS handles compression via -c flag
    Ciphers aes128-gcm@openssh.com  # Fastest modern cipher
    ControlMaster auto       # Connection multiplexing
    ControlPath /tmp/ssh-%r@%h:%p
    ControlPersist 600
```

## Incremental Replication

Incremental sends transmit only changed blocks between two snapshots.

```bash
# Initial full send
zfs send -R tank/data@monday | ssh remote zfs recv backup/data

# Incremental send (only changes between monday and tuesday)
zfs send -i tank/data@monday tank/data@tuesday | ssh remote zfs recv backup/data

# Incremental with all intermediate snapshots preserved
zfs send -I tank/data@monday tank/data@friday | ssh remote zfs recv backup/data
```

### Incremental Replication Workflow

1. Create initial snapshot and full send
2. For each subsequent replication:
   a. Create new snapshot on source
   b. Incremental send from last-sent snapshot to new snapshot
   c. Verify receipt on target
   d. Destroy old snapshots (keep at least the last-sent on both sides)

**Critical**: Both source and target must share a common snapshot. Never destroy the last-replicated snapshot on either side until a newer common snapshot exists.

## Encrypted Send

```bash
# Raw send preserves encryption (receiver does not need the key)
zfs send -w tank/encrypted@snap1 | ssh remote zfs recv backup/encrypted

# The remote side stores encrypted blocks — cannot read data without key
# Useful for offsite backup to untrusted storage

# To receive and re-encrypt with a different key, send decrypted:
zfs send tank/encrypted@snap1 | ssh remote zfs recv -o encryption=aes-256-gcm -o keyformat=passphrase backup/reencrypted
```

## Automated Replication

### Using syncoid (sanoid/syncoid suite)

The most common production replication tool. Install `sanoid` package.

```bash
# Basic sync (handles incremental automatically)
syncoid tank/data remote:backup/data

# Recursive sync
syncoid -r tank remote:backup/tank

# With encryption preservation
syncoid --sendoptions="w" tank/encrypted remote:backup/encrypted

# Cron job for hourly replication
0 * * * * /usr/sbin/syncoid -r tank remote:backup/tank --no-sync-snap 2>&1 | logger -t syncoid
```

### Using sanoid for Snapshot Policy

```ini
# /etc/sanoid/sanoid.conf
[tank/data]
    use_template = production
    recursive = yes

[template_production]
    hourly = 24
    daily = 30
    monthly = 12
    yearly = 2
    autosnap = yes
    autoprune = yes
```

```bash
# Run via cron every 15 minutes
*/15 * * * * /usr/sbin/sanoid --cron
```

## Production Distributed Replication

For production-grade distributed storage with data replication across multiple hosts:

### Architecture Pattern: Primary + Replicas

```
Primary Server (tank)
  ├── zfs send ──> Replica 1 (backup1/tank) [same site]
  └── zfs send ──> Replica 2 (backup2/tank) [remote site]
```

### Setup

**1. Dedicated replication user with minimal privileges:**

```bash
# On each replica host
useradd -m -s /bin/bash zfsrepl

# Grant only necessary ZFS permissions
zfs allow -u zfsrepl create,mount,receive,destroy,rollback,hold,release backup
```

**2. SSH key-based auth (no passphrase for automation):**

```bash
# On primary
ssh-keygen -t ed25519 -f /root/.ssh/zfsrepl_key -N ""
ssh-copy-id -i /root/.ssh/zfsrepl_key zfsrepl@replica1
ssh-copy-id -i /root/.ssh/zfsrepl_key zfsrepl@replica2
```

**3. Replication script with error handling:**

```bash
#!/bin/bash
# /usr/local/bin/zfs-replicate.sh
set -euo pipefail

DATASET="tank/data"
SNAP_PREFIX="repl"
REPLICAS=("zfsrepl@replica1:backup/data" "zfsrepl@replica2:backup/data")
SSH_KEY="/root/.ssh/zfsrepl_key"
SNAP="${DATASET}@${SNAP_PREFIX}_$(date +%Y%m%d_%H%M%S)"

# Create new snapshot
zfs snapshot -r "$SNAP"

for target in "${REPLICAS[@]}"; do
    IFS=':' read -r host dataset <<< "$target"

    # Find last common snapshot
    last_common=$(ssh -i "$SSH_KEY" "$host" \
        "zfs list -H -o name -t snapshot -r $dataset" 2>/dev/null | \
        grep "${SNAP_PREFIX}_" | tail -1 | awk -F@ '{print $2}')

    if [ -z "$last_common" ]; then
        echo "Initial full send to $host:$dataset"
        zfs send -Rw "$SNAP" | ssh -i "$SSH_KEY" "$host" "zfs recv -F $dataset"
    else
        echo "Incremental send to $host:$dataset from @$last_common"
        zfs send -RwI "@${last_common}" "$SNAP" | \
            ssh -i "$SSH_KEY" "$host" "zfs recv -F $dataset"
    fi
done

echo "Replication complete: $SNAP"
```

**4. Monitoring and alerting:**

```bash
# Verify replication is current (add to monitoring)
last_snap=$(ssh -i "$SSH_KEY" zfsrepl@replica1 \
    "zfs list -H -o name -t snapshot -r backup/data" | tail -1)
snap_time=$(echo "$last_snap" | grep -oP '\d{8}_\d{6}')
# Alert if last replication > threshold age
```

### Multi-Site Considerations

- Use `zfs send -c` to reduce bandwidth (send compressed blocks)
- Use `zfs send -w` for encrypted offsite replicas (zero-knowledge backup)
- Use `mbuffer` or `pv` to handle network latency
- Stagger replication schedules to avoid bandwidth contention
- Monitor replication lag as a key metric

## Snapshot Rotation Policies

### Simple Rotation Script

```bash
#!/bin/bash
# Keep last N snapshots per type
DATASET="tank/data"

# Destroy snapshots older than retention
zfs list -H -o name -t snapshot -r "$DATASET" | \
    grep "@daily_" | head -n -30 | xargs -rn1 zfs destroy

zfs list -H -o name -t snapshot -r "$DATASET" | \
    grep "@hourly_" | head -n -24 | xargs -rn1 zfs destroy
```

### Naming Convention

Use consistent, sortable snapshot names:
```
tank/data@hourly_2024-01-15_14:00
tank/data@daily_2024-01-15
tank/data@monthly_2024-01
tank/data@repl_20240115_140000  (replication snapshots)
```

### references/troubleshooting.md

# ZFS Troubleshooting Guide

## Table of Contents
- [Pool Health Diagnostics](#pool-health-diagnostics)
- [Degraded Pool Recovery](#degraded-pool-recovery)
- [Scrub Errors](#scrub-errors)
- [Data Corruption](#data-corruption)
- [Performance Issues](#performance-issues)
- [Import/Export Problems](#importexport-problems)
- [Capacity Issues](#capacity-issues)
- [Common Mistakes](#common-mistakes)

## Pool Health Diagnostics

### Quick Status Check

```bash
# Overall pool status (most important command)
zpool status -v

# Pool I/O statistics
zpool iostat -v 5      # 5-second interval

# All pool details
zpool get all tank

# Dataset space usage
zfs list -o name,used,avail,refer,mountpoint -r tank
```

### Reading zpool status Output

```
pool: tank
state: DEGRADED
status: One or more devices has been removed by the FMA agent.
action: Online the device using 'zpool online' or replace the device with
        'zpool replace'.
scan: scrub repaired 0B in 03:45:12 with 0 errors on Sun Jan 14 03:45:12 2024
config:
    NAME                                    STATE     READ WRITE CKSUM
    tank                                    DEGRADED     0     0     0
      mirror-0                              DEGRADED     0     0     0
        /dev/disk/by-id/scsi-SATA_disk1     ONLINE       0     0     0
        /dev/disk/by-id/scsi-SATA_disk2     REMOVED      0     0     0
```

**Key columns**:
- `READ`: Read errors (correctable if redundancy exists)
- `WRITE`: Write errors (data may be lost)
- `CKSUM`: Checksum errors (data corruption detected)

**States**: `ONLINE` > `DEGRADED` > `FAULTED` > `REMOVED` > `UNAVAIL`

## Degraded Pool Recovery

### Replacing a Failed Drive

```bash
# 1. Identify the failed device
zpool status tank

# 2. If disk is still present but failing, offline it
zpool offline tank /dev/disk/by-id/old-disk

# 3. Physically replace the drive

# 4. Replace in ZFS (starts resilver)
zpool replace tank /dev/disk/by-id/old-disk /dev/disk/by-id/new-disk

# If old disk is already gone and new disk is in same slot:
zpool replace tank /dev/disk/by-id/old-disk /dev/disk/by-id/new-disk

# 5. Monitor resilver progress
zpool status tank
# Look for: "scan: resilver in progress"
```

### Resilver Time Expectations

- Mirrors: Fastest (only copies used blocks)
- raidz1/2/3: Slower (must recalculate parity across all disks in vdev)
- Larger pools take longer — this is why raidz1 with large disks is risky

### Clearing Transient Errors

```bash
# Clear error counters after resolving the cause
zpool clear tank

# Clear errors for a specific device
zpool clear tank /dev/disk/by-id/device
```

## Scrub Errors

### Understanding Scrub Results

```bash
# Start a scrub
zpool scrub tank

# Check scrub progress
zpool status tank | grep scan

# Possible outcomes:
# "scrub repaired 0B ... with 0 errors" — healthy
# "scrub repaired 512B ... with 0 errors" — corruption found and auto-fixed via redundancy
# "scrub ... with 5 errors" — corruption found, could NOT repair (insufficient redundancy)
```

### Responding to Scrub Errors

**If errors were repaired (0 errors, repaired > 0)**:
- ZFS self-healed using redundant copies
- Check SMART data on all disks: `smartctl -a /dev/sdX`
- If a disk shows SMART warnings, plan proactive replacement

**If errors were NOT repaired (errors > 0)**:
```bash
# List affected files
zpool status -v tank
# Shows files with permanent errors

# Check specific file integrity
sha256sum /path/to/affected/file

# Restore affected files from backup or snapshot
cp /tank/.zfs/snapshot/last-good/path/to/file /tank/path/to/file
```

### Scrub Schedule

Run scrubs regularly:
```bash
# Weekly scrub via cron (Sunday 2am)
0 2 * * 0 /sbin/zpool scrub tank

# Monthly for large pools (1st of month, 2am)
0 2 1 * * /sbin/zpool scrub tank
```

Frequency depends on pool size and risk tolerance. Weekly for critical data, monthly for large archival pools.

## Data Corruption

### When Checksums Detect Corruption

ZFS detects corruption via checksums. With redundancy (mirror/raidz), it auto-heals. Without:

```bash
# 1. Check pool status for error details
zpool status -v tank

# 2. If copies=2 or higher, ZFS may self-heal
# Otherwise, restore from snapshot:
zfs rollback tank/data@last-good-snapshot

# 3. Or restore specific files from snapshot
cp /tank/data/.zfs/snapshot/last-good/corrupted-file /tank/data/corrupted-file
```

### Preventing Data Loss

1. **Use redundancy** (mirror or raidz2 minimum)
2. **Use `copies=2`** for critical datasets without pool-level redundancy
3. **Regular scrubs** catch silent corruption early
4. **Offsite replication** is your last-resort recovery option
5. **ECC RAM** prevents bitflips from corrupting in-flight data (strongly recommended)

## Performance Issues

### Diagnosing Slow Performance

```bash
# Pool I/O stats (check for saturation)
zpool iostat -v 2

# ARC hit rate (should be > 90% for read-heavy workloads)
cat /proc/spl/kstat/zfs/arcstats | grep -E "^hits|^misses"

# TXG sync times (should be < 5 seconds normally)
# Long sync times indicate write bottleneck
cat /proc/spl/kstat/zfs/txgs

# Check for slow devices
zpool iostat -v -l 2   # latency mode
```

### Common Performance Fixes

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| Slow reads, low ARC hit rate | Insufficient ARC | Increase `zfs_arc_max` |
| Slow sync writes | No SLOG, slow disks | Add SLOG (mirrored NVMe) |
| Slow metadata ops (ls, find) | Metadata on HDDs | Add special vdev |
| Pool 80%+ full | Fragmentation, CoW overhead | Free space or expand pool |
| High CKSUM errors | Failing disk | Replace disk |
| CPU-bound compression | Wrong compression algo | Switch to `lz4` |

### Fragmentation

ZFS performance degrades as pools fill past ~80% capacity. CoW requires free space to write new block copies.

```bash
# Check fragmentation
zpool list -o name,frag,cap

# If >80% full: add vdevs, delete old snapshots, or migrate data
```

## Import/Export Problems

```bash
# Export pool (safe unmount)
zpool export tank

# Import pool
zpool import tank

# List importable pools (scan for pools)
zpool import

# Import with alternate root
zpool import -R /mnt tank

# Force import (pool was not cleanly exported)
zpool import -f tank

# Import read-only (safe for forensics or recovery)
zpool import -o readonly=on tank

# Pool not found — search specific device directory
zpool import -d /dev/disk/by-id

# Import pool that was last used on different system
zpool import -f tank
```

### "Pool is busy" on Export

```bash
# Find processes using pool mountpoints
lsof +D /tank
fuser -m /tank

# Force export (may cause data loss if writes in flight)
zpool export -f tank
```

## Capacity Issues

### Finding Space

```bash
# Dataset and snapshot space usage
zfs list -o name,used,usedbysnapshots,usedbydataset -r tank -s used

# Largest snapshots
zfs list -t snapshot -o name,used -s used -r tank | tail -20

# Compressratio — see effective space savings
zfs get compressratio tank
```

### Expanding Pool

```bash
# Add a new vdev (CAUTION: must match existing topology for balance)
zpool add tank mirror /dev/disk/by-id/new-disk1 /dev/disk/by-id/new-disk2

# Replace disks with larger ones + autoexpand
zpool set autoexpand=on tank
# Replace each disk one at a time, wait for resilver between each
zpool replace tank /dev/disk/by-id/small-disk /dev/disk/by-id/large-disk
```

**Warning**: You cannot remove vdevs from a pool (except cache, log, and special vdevs on OpenZFS 2.0+). Plan pool topology carefully.

## Common Mistakes

| Mistake | Consequence | Prevention |
|---------|-------------|------------|
| File-backed pools in production | No self-healing, poor performance | Use real block devices |
| Using `/dev/sdX` names | Device letters change on reboot | Use `/dev/disk/by-id/` |
| raidz1 with large drives | Vulnerable during long resilver | Use raidz2 or mirrors |
| Mixing vdev types/sizes | Uneven data distribution | Keep vdevs uniform |
| Pool > 80% full | Severe performance degradation | Monitor capacity, plan expansion |
| Destroying common snapshot | Breaks incremental replication | Always verify before destroying |
| `sync=disabled` in production | Data loss on power failure | Leave `sync=standard` |
| Dedup without sufficient RAM | Catastrophic performance | Calculate DDT size first |
| No regular scrubs | Silent corruption goes undetected | Schedule weekly/monthly scrubs |
| No ECC RAM | Bitflips corrupt data undetected | Use ECC for production ZFS |

### references/workload-tuning.md

# ZFS Workload Tuning Guide

## Table of Contents
- [Production vs Testing Warning](#production-vs-testing-warning)
- [Recordsize by Workload](#recordsize-by-workload)
- [Compression Recommendations](#compression-recommendations)
- [Deduplication Guidance](#deduplication-guidance)
- [Special Vdev (Metadata/Small Blocks)](#special-vdev)
- [SLOG (ZIL) and L2ARC](#slog-and-l2arc)
- [ARC Tuning](#arc-tuning)
- [Pool Layout Recommendations](#pool-layout-recommendations)

## Production vs Testing Warning

**CRITICAL: Never use file-backed (loopback) pools in production.**

File-backed pools (`truncate -s 10G /path/file` + `zpool create tank /path/file`) are acceptable ONLY for:
- Learning ZFS commands
- Testing pool configurations
- CI/CD pipeline testing
- Development environments

File-backed pools in production **forfeit**:
- ZFS self-healing (checksums cannot detect underlying filesystem corruption)
- Predictable I/O performance (double filesystem overhead)
- Direct disk error detection (SMART, sector errors hidden by host filesystem)
- Write reliability (host filesystem may reorder writes, defeating ZIL guarantees)

**Always use real block devices for production:**
```bash
# Linux — use /dev/disk/by-id/ for stable device names
zpool create tank mirror \
  /dev/disk/by-id/scsi-SATA_WDC_WD40EFRX_WD-WCC4E1234567 \
  /dev/disk/by-id/scsi-SATA_WDC_WD40EFRX_WD-WCC4E7654321

# macOS — use /dev/diskN identifiers
zpool create tank mirror /dev/disk2 /dev/disk3
```

Use `/dev/disk/by-id/` on Linux (not `/dev/sdX`) because device letters can change across reboots.

## Recordsize by Workload

| Workload | Recordsize | Rationale |
|----------|-----------|-----------|
| PostgreSQL | `8K` | Matches PG page size. Set `full_page_writes=off` with ZFS CoW. |
| MySQL/InnoDB | `16K` | Matches InnoDB page size. Disable InnoDB doublewrite buffer. |
| MongoDB (WiredTiger) | `64K` | WiredTiger default block size. |
| SQLite | `64K` | Good balance for typical SQLite I/O. |
| VM disk images (zvol) | `64K` | Match guest filesystem block size or use volblocksize. |
| General file server / NAS | `128K` (default) | Good for mixed workloads with mostly sequential reads. |
| Media files (video/images) | `1M` | Large sequential I/O benefits from large records. |
| Backup target (zfs recv) | `1M` | Optimizes for sequential write throughput. |
| Torrents / download staging | `1M` | Large sequential writes. |
| Small files (source code, configs) | `64K`-`128K` | Default is fine; smaller recordsize wastes metadata overhead. |

```bash
# Set recordsize BEFORE writing data
zfs set recordsize=8K tank/postgres
```

## Compression Recommendations

**Rule: Always enable compression.** The CPU cost is negligible and even incompressible data has near-zero overhead with `lz4`.

| Workload | Algorithm | Notes |
|----------|-----------|-------|
| General / default | `lz4` | Best default. Near-zero CPU overhead. |
| NAS / file server | `zstd` or `lz4` | `zstd` for better ratio if CPU is available. |
| Databases | `lz4` | Minimize latency. |
| Log files | `zstd-3` to `zstd-7` | Logs compress extremely well. |
| Backup datasets | `zstd-3` | Good ratio for archival. |
| Already-compressed media | `lz4` | `lz4` detects incompressible data and skips quickly. |

## Deduplication Guidance

**Default recommendation: Do NOT enable dedup.** Dedup is almost never worth it.

### Why Dedup Is Usually Wrong

- Requires ~320 bytes of RAM per block in the Dedup Table (DDT)
- At 128K recordsize: ~5 GB RAM per 1 TB of data
- At 8K recordsize: ~80 GB RAM per 1 TB of data
- If DDT spills to disk, performance collapses catastrophically
- Cannot easily disable once enabled (existing data stays deduped)

### When Dedup Might Be Appropriate

- VM storage with many near-identical VMs
- Backup targets with many identical files across backups
- AND sufficient RAM (calculate DDT size first)
- AND you have verified dedup ratio with: `zdb -S poolname`

### Better Alternatives

- Block cloning (OpenZFS 2.2+): `cp --reflink=always` — free dedup at file level
- Compression: Gets most of the space savings with none of the RAM cost

## Special Vdev

A special vdev stores metadata and optionally small file blocks on fast storage (NVMe) while bulk data stays on slower disks.

```bash
# Add special vdev (mirrored NVMe for safety)
zpool add tank special mirror /dev/disk/by-id/nvme-device1 /dev/disk/by-id/nvme-device2

# Direct small blocks to special vdev
zfs set special_small_blocks=64K tank
```

**When to use**: Pools with spinning disks where metadata operations (ls, find, stat) are slow. Dramatically improves random I/O and metadata-heavy workloads.

**Warning**: Loss of special vdev = loss of pool. Always mirror special vdevs.

## SLOG and L2ARC

### SLOG (Separate ZFS Intent Log)

Accelerates synchronous writes by placing the ZIL on fast, durable storage.

```bash
zpool add tank log mirror /dev/disk/by-id/nvme-log1 /dev/disk/by-id/nvme-log2
```

**When to use**: Workloads with heavy sync writes (NFS, databases, ESXi).
**Requirements**: Must have power-loss protection (enterprise NVMe/SSD with capacitor-backed cache).
**Sizing**: 5-10 GB is typically sufficient; larger is wasted.

### L2ARC (Level 2 Adaptive Replacement Cache)

Extends ARC read cache to SSD/NVMe.

```bash
zpool add tank cache /dev/disk/by-id/nvme-cache1
```

**When to use**: Working set exceeds available RAM AND random read heavy.
**Trade-off**: Consumes ~70 bytes of ARC RAM per L2ARC block for index. On RAM-constrained systems, L2ARC can make things worse.
**Skip if**: Sufficient RAM for working set or sequential workloads.

## ARC Tuning

### Linux

```bash
# Check current ARC size
cat /proc/spl/kstat/zfs/arcstats | grep -E "^c_|^size"

# Set max ARC size (e.g., 32 GB on 64 GB system)
echo 34359738368 > /sys/module/zfs/parameters/zfs_arc_max

# Persist across reboots — add to /etc/modprobe.d/zfs.conf:
options zfs zfs_arc_max=34359738368
```

### Guidelines

| System Role | ARC Size Recommendation |
|-------------|------------------------|
| Dedicated NAS/storage | 50-75% of RAM |
| Database server | 25-50% of RAM (leave room for DB cache) |
| General server | 25-50% of RAM |
| VM host | 15-25% of RAM (VMs need their own RAM) |
| Desktop | 25-50% of RAM |

ARC is released under memory pressure, but setting an explicit max prevents ZFS from competing with application caches.

## Pool Layout Recommendations

### Redundancy Levels

| Layout | Min Disks | Usable Space | Fault Tolerance | Use Case |
|--------|-----------|-------------|-----------------|----------|
| `mirror` | 2 | 50% | 1 disk per mirror | Best performance, good for small arrays |
| `raidz1` | 3+ | N-1 disks | 1 disk | Small arrays, non-critical data |
| `raidz2` | 4+ | N-2 disks | 2 disks | **Recommended minimum for production** |
| `raidz3` | 5+ | N-3 disks | 3 disks | Large arrays with long resilver times |
| `draid` | many | varies | configurable | Very large pools (50+ disks) for faster resilver |

### Production Guidelines

- **Never use raidz1 with drives > 2TB** — resilver time during single-disk failure leaves pool vulnerable.
- **Prefer mirrors for databases** — best random I/O performance and fastest resilver.
- **Use raidz2 as minimum for data you care about.**
- **Keep vdev sizes uniform** — mismatched vdevs cause uneven data distribution.
- **Wide vdevs (>8 disks) hurt performance** — prefer more narrow vdevs. E.g., 3x 4-disk raidz1 outperforms 1x 12-disk raidz1 for random I/O.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mightybyte",
  "slug": "zfs",
  "displayName": "ZFS",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771432772724,
    "commit": "https://github.com/openclaw/skills/commit/47171357e64fcc0cc1edf687cfe96f8a4d269e2c"
  },
  "history": []
}
```

### scripts/zfs_health_check.sh

```shell
#!/usr/bin/env bash
# ZFS Health Check — summarizes pool and dataset status
# Usage: bash zfs_health_check.sh [pool_name]
# If no pool name given, checks all pools.

set -euo pipefail

RED='\033[0;31m'
YELLOW='\033[1;33m'
GREEN='\033[0;32m'
NC='\033[0m'

POOL="${1:-}"

print_header() {
    echo ""
    echo "=========================================="
    echo " $1"
    echo "=========================================="
}

check_pool_status() {
    local pool="$1"
    local state
    state=$(zpool get -H -o value health "$pool")

    case "$state" in
        ONLINE)  echo -e "  State: ${GREEN}${state}${NC}" ;;
        DEGRADED) echo -e "  State: ${YELLOW}${state}${NC} — pool is running with reduced redundancy" ;;
        FAULTED) echo -e "  State: ${RED}${state}${NC} — pool cannot serve I/O" ;;
        *)       echo -e "  State: ${RED}${state}${NC}" ;;
    esac
}

check_pool_capacity() {
    local pool="$1"
    local cap
    cap=$(zpool get -H -o value capacity "$pool" | tr -d '%')

    if [ "$cap" -ge 90 ]; then
        echo -e "  Capacity: ${RED}${cap}%${NC} — CRITICAL: performance severely degraded"
    elif [ "$cap" -ge 80 ]; then
        echo -e "  Capacity: ${YELLOW}${cap}%${NC} — WARNING: approaching performance degradation"
    else
        echo -e "  Capacity: ${GREEN}${cap}%${NC}"
    fi
}

check_pool_errors() {
    local pool="$1"
    local errors
    errors=$(zpool status "$pool" | grep -c "DEGRADED\|FAULTED\|REMOVED\|UNAVAIL" || true)

    if [ "$errors" -gt 0 ]; then
        echo -e "  Devices with issues: ${RED}${errors}${NC}"
        zpool status "$pool" | grep -E "DEGRADED|FAULTED|REMOVED|UNAVAIL" | sed 's/^/    /'
    else
        echo -e "  Device errors: ${GREEN}none${NC}"
    fi
}

check_scrub_status() {
    local pool="$1"
    local scan_line
    scan_line=$(zpool status "$pool" | grep "scan:" || echo "  scan: no scrubs performed")

    if echo "$scan_line" | grep -q "scrub in progress"; then
        echo -e "  Scrub: ${YELLOW}in progress${NC}"
        zpool status "$pool" | grep -A1 "scan:" | sed 's/^/    /'
    elif echo "$scan_line" | grep -q "with 0 errors"; then
        echo -e "  Last scrub: ${GREEN}clean${NC}"
        echo "    $scan_line"
    elif echo "$scan_line" | grep -q "errors"; then
        echo -e "  Last scrub: ${RED}errors found${NC}"
        echo "    $scan_line"
    else
        echo -e "  Scrub: ${YELLOW}no scrubs performed${NC}"
    fi
}

check_io_errors() {
    local pool="$1"
    local total_errors
    total_errors=$(zpool status "$pool" | awk '/READ WRITE CKSUM/{found=1; next} found && /^ /{sum+=$3+$4+$5} END{print sum+0}')

    if [ "$total_errors" -gt 0 ]; then
        echo -e "  I/O errors (read+write+cksum): ${RED}${total_errors}${NC}"
    else
        echo -e "  I/O errors: ${GREEN}0${NC}"
    fi
}

# Determine pools to check
if [ -n "$POOL" ]; then
    pools="$POOL"
else
    pools=$(zpool list -H -o name 2>/dev/null || true)
fi

if [ -z "$pools" ]; then
    echo "No ZFS pools found."
    exit 0
fi

print_header "ZFS Health Check — $(date '+%Y-%m-%d %H:%M:%S')"

for pool in $pools; do
    echo ""
    echo "--- Pool: $pool ---"
    check_pool_status "$pool"
    check_pool_capacity "$pool"
    check_pool_errors "$pool"
    check_io_errors "$pool"
    check_scrub_status "$pool"
done

# Dataset summary
print_header "Dataset Overview"
zpool list -o name,size,alloc,free,frag,cap,health
echo ""
zfs list -o name,used,avail,refer,mountpoint -r ${POOL:-} 2>/dev/null | head -50

# Check for file-backed vdevs (warning)
echo ""
for pool in $pools; do
    file_vdevs=$(zpool status "$pool" | grep -E "^\s+/" | grep -v "/dev/" || true)
    if [ -n "$file_vdevs" ]; then
        echo -e "${YELLOW}WARNING: Pool '$pool' contains file-backed vdevs (not suitable for production):${NC}"
        echo "$file_vdevs" | sed 's/^/  /'
    fi
done

echo ""
echo "Health check complete."
```

