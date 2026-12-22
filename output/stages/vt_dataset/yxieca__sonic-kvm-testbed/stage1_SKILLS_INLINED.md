---
name: sonic-kvm-testbed
description: Deploy and manage a SONiC sonic-mgmt KVM virtual testbed with cEOS neighbors for running pytest-based network tests. Use when setting up a local KVM testbed, deploying T0/T1/T1-LAG topologies with converged cEOS peers, troubleshooting testbed-cli.sh or deploy-mg issues, tearing down and redeploying testbeds, or running sonic-mgmt test cases against a virtual SONiC switch (sonic-vs).
---

# SONiC KVM Virtual Testbed

Deploy a local sonic-mgmt KVM testbed with cEOS neighbors on a single machine.

## Architecture

```
Host Machine (KVM + Docker)
├── vlab-XX (KVM VM running sonic-vs) — DUT
├── ceos_vmsX-Y_VMZZ (Docker) — cEOS neighbor(s)
├── ptf_vmsX-Y (Docker) — PTF test traffic generator
└── sonic-mgmt (Docker) — Ansible + pytest framework
```

Management network: `br1` bridge, `10.250.0.0/24` (host at `.1`).

## Supported Topologies

| Testbed Name | Topo | DUT | VM Base | Neighbors (raw → converged) |
|---|---|---|---|---|
| `vms-kvm-t0` | t0 | vlab-01 | VM0100 | 4 → 1 cEOS |
| `vms-kvm-t1-lag` | t1-lag | vlab-03 | VM0104 | 24 → 2 cEOS |

Use `use_converged_peers: true` in vtestbed.yaml to reduce cEOS containers via multi-VRF convergence (requires PR #22399 in master branch).

## Prerequisites

- Ubuntu 20.04/22.04/24.04, KVM enabled (`kvm-ok`)
- 30GB+ RAM (for single topo) or 20GB+ with reduced VM memory
- Docker installed, user in `docker`, `kvm`, `libvirt` groups
- Built `sonic-vs.img.gz` from sonic-buildimage
- cEOS image file (e.g., `cEOS64-lab-4.32.5M.tar.xz`)
- `sshpass` installed on host

## Deploy Procedure

### 1. Initial Setup (one-time)

```bash
# Clone repo
git clone https://github.com/sonic-net/sonic-mgmt.git ~/sonic-mgmt
cd ~/sonic-mgmt && git checkout master  # PR #22399 needed for auto-convergence

# Prepare images
mkdir -p ~/veos-vm/images ~/sonic-vm/images
gunzip -k sonic-vs.img.gz
cp sonic-vs.img ~/veos-vm/images/ && cp sonic-vs.img ~/sonic-vm/images/

# Import cEOS (docker import, NOT docker load)
xz -d cEOS64-lab-4.32.5M.tar.xz
docker import cEOS64-lab-4.32.5M.tar ceosimage:4.32.5M

# Management bridge
cd ~/sonic-mgmt/ansible && sudo ./setup-management-network.sh

# debian:jessie dependency
docker pull publicmirror.azurecr.io/debian:jessie
docker tag publicmirror.azurecr.io/debian:jessie debian:jessie

# sonic-mgmt container
./setup-container.sh -n sonic-mgmt -d /data

# Create vault password file
echo "abc" > ~/sonic-mgmt/ansible/password.txt
```

### 2. Configure Credentials and Settings

See [references/credentials.md](references/credentials.md) for all config files.

**Critical files** (these reset on git operations — automate fixes in a script):

| File | Key Setting | Why |
|---|---|---|
| `group_vars/vm_host/creds.yml` | `vm_host_user: <your_user>` | Host SSH access |
| `group_vars/all/creds.yml` | `sonic_login: "<dut_user>"` | DUT SSH user (matches sonic-vs build user) |
| `group_vars/all/ceos.yml` | `skip_ceos_image_downloading: true` | Use local cEOS image |
| `group_vars/vm_host/main.yml` | `max_fp_num: 127` | Default 4 is too low for T0/T1 |
| `veos_vtb` | `ansible_user: <your_user>` | Inventory host user |
| `veos` | Comment out `STR-ACS-SERV-01` | Avoid dual-host conflict |
| `vars/docker_registry.yml` | Remove `:443` from host | `:443` causes docker pull to hang |
| `vtestbed.yaml` | `use_converged_peers: true` | Enable multi-VRF convergence |

**Create a fix script** to re-apply all settings. Run it before EVERY testbed operation.

### 3. Deploy Topology

```bash
# Fix configs + remove stale .bak
bash fix-configs.sh
rm -f vars/topo_<TOPO>.yml.bak

# Inside sonic-mgmt container:
./testbed-cli.sh -t vtestbed.yaml add-topo <TESTBED_NAME> password.txt
```

**Duration**: ~15-20 minutes (VM boot + cEOS startup).

### 4. Post-Deploy DUT Setup

After `add-topo`, the DUT boots with the build user. The `multi_passwd_ssh` plugin expects `admin`:

```bash
# SSH to DUT as build user
ssh <build_user>@<DUT_IP>

# Create admin user
sudo useradd -m -s /bin/bash -G sudo,docker admin
echo 'admin:password' | sudo chpasswd
sudo bash -c "echo 'admin ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/admin"

# Fix docker socket
sudo chmod 666 /var/run/docker.sock
```

### 5. Deploy Minigraph

```bash
# Fix configs + remove .bak AGAIN (they revert!)
bash fix-configs.sh
rm -f vars/topo_<TOPO>.yml.bak

./testbed-cli.sh -t vtestbed.yaml deploy-mg <TESTBED_NAME> veos_vtb password.txt
```

**Duration**: ~5-10 minutes.

### 6. Verify

```bash
# Check containers
docker ps | grep -E "ceos|ptf"

# Check BGP (use admin after deploy-mg)
sshpass -p password ssh admin@<DUT_IP> "show ip bgp summary"
```

**Expected BGP state with converged peers:**
- T0: ARISTA01T1 Established (6400 prefixes), ARISTA02-04T1 Active (normal — VRF peers without physical port-channels)
- T1-LAG: 17/24 sessions up (all T0 + 1 T2 spine; remaining T2 spines Active)

### 7. Run Tests

```bash
cd /data/sonic-mgmt/tests
./run_tests.sh -n <TESTBED_NAME> -d <DUT_NAME> -c <test_path> \
  -f vtestbed.yaml -i ../ansible/veos_vtb
```

## Teardown

```bash
bash fix-configs.sh
rm -f vars/topo_<TOPO>.yml.bak
./testbed-cli.sh -t vtestbed.yaml remove-topo <TESTBED_NAME> password.txt
```

**Duration**: ~12-15 minutes.

## Critical Gotchas

1. **Config files revert** during git and testbed operations — run fix script before EVERY command
2. **Remove `.bak` files** before `add-topo` — stale backups cause `KeyError` in converger
3. **`docker import`** for cEOS (not `docker load`)
4. **`:443` in docker_registry_host** silently hangs docker pulls
5. **`max_fp_num: 4`** is too low — set to 127
6. **`br1` bridge is not persistent** across reboots — add netplan config
7. **Non-admin builds**: sonic-vs uses the build machine's username, not `admin`
8. **`use_converged_peers: true`** requires master branch (PR #22399) for auto-convergence

## Troubleshooting

See [references/troubleshooting.md](references/troubleshooting.md) for detailed diagnosis of common failures.

## [Additional Markdown]

### references/credentials.md

# Credentials Configuration

## The Build User Problem

The default user in a sonic-vs image depends on who built it:
- **CI-built images** (from Azure Pipelines): default user is `admin`
- **Locally built images**: default user matches the build machine's username (e.g. `yxieca`)

The `sonic_login` in `group_vars/all/creds.yml` **must match** the image's default user, otherwise kickstart fails silently (no management IP, SSH unreachable).

**After every fresh deploy**, create the missing user on the DUT:

```bash
# For CI image (has admin, needs your local user):
ssh admin@<DUT_IP>
sudo useradd -m -s /bin/bash -G sudo,docker <your_user>
echo '<your_user>:password' | sudo chpasswd
sudo bash -c "echo '<your_user> ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/<your_user>"

# For local build (has your user, needs admin):
ssh <your_user>@<DUT_IP>
sudo useradd -m -s /bin/bash -G sudo,docker admin
echo 'admin:password' | sudo chpasswd
sudo bash -c "echo 'admin ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/admin"

# Always fix docker socket:
sudo chmod 666 /var/run/docker.sock
```

### Identifying the Build User

Mount the QCOW2 image to check:
```bash
sudo modprobe nbd max_part=8
sudo qemu-nbd --connect=/dev/nbd0 sonic-vs.img
sudo mount /dev/nbd0p3 /mnt
sudo mount -t squashfs /mnt/image-*/fs.squashfs /mnt2
grep -v nologin /mnt2/etc/passwd  # Look for UID 1000
sudo umount /mnt2 && sudo umount /mnt && sudo qemu-nbd -d /dev/nbd0
```

## Files to Configure

All paths relative to `sonic-mgmt/ansible/`.

### group_vars/all/creds.yml

```yaml
sonic_login: "<build_user>"  # "admin" for CI images, your username for local builds
sonic_password: "password"
ansible_altpassword: "YourPaSsWoRd"
```

### group_vars/vm_host/creds.yml

```yaml
ansible_user: <host_user>
ansible_password: ''
ansible_become_password: ''
vm_host_user: <host_user>
vm_host_password: ''
vm_host_become_password: ''
```

### group_vars/lab/secrets.yml

```yaml
sonicadmin_user: "admin"
sonicadmin_password: "password"
sonicadmin_initial_password: "password"
```

### group_vars/all/ceos.yml

```yaml
skip_ceos_image_downloading: true
```

### group_vars/vm_host/main.yml

```yaml
max_fp_num: 127  # Default 4 is too low for T0/T1
```

### veos_vtb (inventory)

Set `ansible_user` for your vm_host entry:
```ini
STR-ACS-VSERV-01 ansible_host=10.250.0.1 ansible_user=<host_user>
```

### veos (inventory)

Comment out `STR-ACS-SERV-01` to avoid dual-host conflict:
```ini
#STR-ACS-SERV-01 ansible_host=...
```

### vars/docker_registry.yml

Remove `:443` — it causes docker pull to hang silently:
```yaml
docker_registry_host: sonicdev-microsoft.azurecr.io
```

### vtestbed.yaml

Add `use_converged_peers: true` under the testbed entry:
```yaml
- conf-name: vms-kvm-t0
  ...
  use_converged_peers: true
```

### password.txt

```bash
echo "abc" > ansible/password.txt
```

### EOS credentials

Default EOS creds are `admin` / `123456` (in `group_vars/eos/creds.yml`).

## Fix Script Template

Create a script to re-apply all settings (they revert on git/testbed operations):

```bash
#!/bin/bash
# fix-configs.sh — Run before EVERY testbed-cli.sh command
ANSIBLE_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$ANSIBLE_DIR"

HOST_USER="$(whoami)"

# vm_host creds
cat > group_vars/vm_host/creds.yml <<EOF
---
ansible_user: $HOST_USER
ansible_password: ''
ansible_become_password: ''
vm_host_user: $HOST_USER
vm_host_password: ''
vm_host_become_password: ''
EOF

# sonic login (set to your build user or admin)
sed -i "s/^sonic_login:.*/sonic_login: \"$HOST_USER\"/" group_vars/all/creds.yml

# skip ceos download
cat > group_vars/all/ceos.yml <<EOF
skip_ceos_image_downloading: true
EOF

# max_fp_num
sed -i 's/^max_fp_num:.*/max_fp_num: 127/' group_vars/vm_host/main.yml

# docker registry — remove :443
sed -i 's/:443//' vars/docker_registry.yml

# veos_vtb inventory — fix ansible_user
sed -i "s/ansible_user=.*/ansible_user=$HOST_USER/" veos_vtb

# veos — comment out STR-ACS-SERV-01
sed -i '/^STR-ACS-SERV-01/s/^/#/' veos

echo "Config fixes applied."
```

### references/troubleshooting.md

# Troubleshooting

## Updating the VS Image

**Symptom**: After `add-topo`, DUT still runs old image despite downloading a new one.
**Cause**: The playbook copies from the **source image** at `<sonic_vm_storage>/images/sonic-vs.img`, NOT from `<root_path>/sonic-vs.img` (download landing zone). If you only replaced the download copy, the playbook still uses the old source.

**Image path chain:**
1. Download landing zone: `~/veos-vm/sonic-vs.img`
2. Source image (what add-topo copies FROM): `~/sonic-vm/images/sonic-vs.img` ← **MUST update this**
3. DUT disk (what VM boots): `~/sonic-vm/disks/sonic_<dut>.img` (playbook copies here if missing)

**Correct procedure:**
```bash
# 1. Copy new image to the SOURCE location
cp ~/veos-vm/sonic-vs.img ~/sonic-vm/images/sonic-vs.img

# 2. Set skip_vsonic_image_downloading: true in group_vars/vm_host/vsonic.yml

# 3. Update sonic_login in group_vars/all/creds.yml to match the image
#    CI image → "admin", local build → your username

# 4. remove-topo (deletes DUT disk) → add-topo (re-copies from source)
./testbed-cli.sh -t vtestbed.yaml -m veos_vtb remove-topo <testbed> password.txt
./testbed-cli.sh -t vtestbed.yaml -m veos_vtb add-topo <testbed> password.txt

# 5. VERIFY the image after deploy
ssh <user>@<DUT_IP> "cat /etc/sonic/sonic_version.yml"
```

**Common mistakes:**
- Copying to `disks/` only — `remove-topo` deletes it, `add-topo` re-copies from `images/`
- Forgetting to update `sonic_login` when switching between CI and local images
- Not setting `skip_vsonic_image_downloading: true` — playbook may overwrite your image

## Kickstart Fails Silently

**Symptom**: `add-topo` reports "Start sonic vm weren't succesfull"; DUT has no management IP; SSH shows "No route to host".
**Cause**: `sonic_login` in `creds.yml` doesn't match the image's default user. Kickstart can't log in via serial console to configure management IP.
**Fix**: Update `sonic_login` to match the image (see [credentials.md](credentials.md)), then redo remove-topo + add-topo.

## Non-admin User Build

**Symptom**: SSH as `admin` to DUT fails; `sonic_kickstart.py` fails.
**Cause**: sonic-vs built by non-`admin` user has that username instead of `admin`.
**Fix**: See [credentials.md](credentials.md) — create `admin` user on DUT and set `sonic_login` in creds.yml.

## Docker Registry :443 Hang

**Symptom**: `add-topo` hangs during PTF container pull, no error output.
**Cause**: `docker_registry_host: sonicdev-microsoft.azurecr.io:443` in `vars/docker_registry.yml`.
**Fix**: Remove `:443`. Pre-pull the PTF image: `docker pull sonicdev-microsoft.azurecr.io/docker-ptf:latest`

## max_fp_num Too Low

**Symptom**: Only first few data port interfaces work; BGP neighbors on higher-indexed ports stay down.
**Cause**: Default `max_fp_num: 4` limits veth pair creation.
**Fix**: Set `max_fp_num: 127` in `group_vars/vm_host/main.yml`.

## Converger KeyError on add-topo

**Symptom**: `testbed-cli.sh add-topo` fails with `KeyError: 'ARISTA02T1'` (or similar).
**Cause**: Stale `vars/topo_<TOPO>.yml.bak` from a previous converged run.
**Fix**: `rm -f vars/topo_*.yml.bak` before running `add-topo`.

## Config Files Revert

**Symptom**: Settings you changed are back to defaults after a testbed operation.
**Cause**: Some ansible tasks or git operations overwrite tracked config files.
**Fix**: Run your fix-configs.sh script before EVERY `testbed-cli.sh` command.

## Docker Permission Denied on DUT

**Symptom**: `deploy-mg` fails at "docker status" with "permission denied".
**Cause**: `admin` user on DUT isn't in docker group, or group hasn't taken effect.
**Fix**: `sudo chmod 666 /var/run/docker.sock` on DUT (quickest), or `sudo usermod -aG docker admin` + re-login.

## BGP Sessions Active (Not Established) with Converged Peers

**Symptom**: Only ARISTA01T1 (or first peer per role) Established; others show Active.
**Cause**: Normal with converged peers — only the prime device per role gets physical port-channels. VRF peers without wired interfaces show Active on the DUT side.
**Impact**: Expected behavior. ExaBGP sessions in PTF handle route injection for all peers.

## Dual-Host Conflict

**Symptom**: `add-topo` fails with "Please use -l server_X" or runs on wrong host.
**Cause**: Both `STR-ACS-SERV-01` (in `veos`) and `STR-ACS-VSERV-01` (in `veos_vtb`) define the same server.
**Fix**: Comment out `STR-ACS-SERV-01` in the `veos` inventory file.

## Ansible Connects as Wrong User

**Symptom**: SSH debug shows wrong user despite `ansible_user` setting.
**Cause**: Stale SSH control socket (ControlPersist) caching old connection.
**Fix**: `rm -f ~/.ansible/cp/*`

## Management Bridge Not Persistent

**Symptom**: `br1` disappears after reboot; DUT unreachable.
**Cause**: `setup-management-network.sh` creates a transient bridge.
**Fix**: Add netplan config:
```yaml
# /etc/netplan/99-br1.yaml
network:
  version: 2
  bridges:
    br1:
      addresses: [10.250.0.1/24]
      mtu: 9100
```

## Docker Daemon Crash After apt upgrade

**Symptom**: Docker commands fail after system package upgrade.
**Fix**:
```bash
sudo systemctl reset-failed docker.service
sudo systemctl restart docker.socket
sudo systemctl restart docker.service
```

## debian:jessie Missing

**Symptom**: Topology setup fails looking for `debian:jessie` image.
**Fix**:
```bash
docker pull publicmirror.azurecr.io/debian:jessie
docker tag publicmirror.azurecr.io/debian:jessie debian:jessie
```

## NTP/Chrony Sync Failure

**Symptom**: `deploy-mg` shows chrony "No suitable source" error.
**Impact**: Non-fatal. Safe to ignore — DUT has no NTP server in isolated testbed.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yxieca",
  "slug": "sonic-kvm-testbed",
  "displayName": "SONiC KVM Testbed",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1772055905983,
    "commit": "https://github.com/openclaw/skills/commit/241c0814c7ffe0ad81f6895b76660c30b04904eb"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771824241222,
      "commit": "https://github.com/openclaw/skills/commit/b88e99d9055daff30a912cc2bf8cabdc0e28e819"
    }
  ]
}
```

