---
name: dokku
description: Installs, upgrades, and uses Dokku to create apps, deploy, run one-off/background tasks, and clean up containers. Use when the user asks to install or upgrade Dokku, deploy to Dokku, install an app, run something in the background, or clean up Dokku/containers. Trigger terms: dokku, install dokku, upgrade dokku, migration guide, deploy, cleanup, prune, containers.
metadata: {"openclaw":{"requires":{"bins":["dokku"]}}}
---

# Dokku

Dokku is a PaaS; commands run on the Dokku host (SSH or local). Prefer running long operations (deploys, builds) in the **background** — use exec with `background: true` or short `yieldMs` when the tool allows.

## Section index

Detailed command syntax and examples live in each section file. Read the relevant file when performing that category of task.

| Section                    | File                                       | Commands / topics                                             |
| -------------------------- | ------------------------------------------ | ------------------------------------------------------------- |
| Apps                       | [apps/commands.md](apps/commands.md)       | create, destroy, list, rename, clone, lock, unlock, report    |
| Config                     | [config/commands.md](config/commands.md)   | get, set, unset, export                                       |
| Domains                    | [domains/commands.md](domains/commands.md) | add, set, remove, set-global, report                          |
| Git / deploy               | [git/commands.md](git/commands.md)         | from-image, set, deploy-branch, git push                      |
| Run (one-off / background) | [run/commands.md](run/commands.md)         | run, run:detached                                             |
| Logs                       | [logs/commands.md](logs/commands.md)       | logs, logs:failed, logs:set                                   |
| Process (ps)               | [ps/commands.md](ps/commands.md)           | scale, rebuild, restart, start, stop                          |
| Plugin                     | [plugin/commands.md](plugin/commands.md)   | list, install, update, uninstall                              |
| Certs                      | [certs/commands.md](certs/commands.md)     | add, remove, generate                                         |
| Nginx                      | [nginx/commands.md](nginx/commands.md)     | build-config, show-config, set                                |
| Storage                    | [storage/commands.md](storage/commands.md) | mount, list                                                   |
| Network                    | [network/commands.md](network/commands.md) | report, bind-all-interfaces                                   |
| **Install**                | [install/commands.md](install/commands.md) | Installing Dokku (bootstrap, post-install, alternatives)      |
| **Upgrade**                | [upgrade/commands.md](upgrade/commands.md) | Upgrading Dokku; check migration guides before upgrading      |
| **Cleanup**                | [cleanup/commands.md](cleanup/commands.md) | Cleaning up Dokku and containers (prune, builder prune, apps) |

## Quick reference

- **Create app:** `dokku apps:create <app-name>`
- **Deploy (git):** Add remote `dokku@<host>:<app-name>`, then `git push dokku <branch>:master`
- **Deploy (image):** `dokku git:from-image <app> <docker-image>`
- **Run in background (Dokku):** `dokku run:detached <app> <cmd>` or `dokku run --detach <app> <cmd>`
- **Agent-side background:** For long deploys/installs, run the shell command via exec with `background: true` or short `yieldMs`; poll or check logs as needed.

For full command details and options, see the section files above.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this skill are documented here. Version numbers align with `clawhub publish --version`.

## [1.0.0] - 2025-02-01

### Added

- Initial release.
- SKILL.md with frontmatter and section index.
- Command sections: apps, config, domains, git, run, logs, ps, plugin, certs, nginx, storage, network.
- Lifecycle sections: install (Dokku installation), upgrade (upgrade + migration guides), cleanup (Docker prune + container/app cleanup).
- Background run guidance: `dokku run:detached`, exec with backgrounding for long deploys.

### README.md

# dokku-skills

OpenClaw/ClawHub skill for **Dokku**: install, upgrade, deploy apps, run one-off/background tasks, and clean up containers.

## What this skill covers

- **Install** — Installing Dokku (bootstrap, post-install, alternatives)
- **Upgrade** — Upgrading Dokku (migration guides, before/after, dokku-update, apt)
- **Cleanup** — Cleaning up Dokku and containers (prune, builder prune, apps)
- **Apps** — create, destroy, list, rename, clone, lock, unlock, report
- **Config, domains, git, run, logs, ps, plugin, certs, nginx, storage, network** — full command reference per namespace

## Install the skill locally

### Option 1: From ClawHub (after publish)

```bash
npm i -g clawhub
clawhub install dokku
```

Then start a new OpenClaw session so the skill is loaded.

### Option 2: Copy into your workspace

Copy the `dokku/` folder into your OpenClaw skills directory:

- **Workspace:** `<workspace>/skills/dokku/`
- **Global:** `~/.openclaw/skills/dokku/`

Start a new OpenClaw session after copying.

## Publish to ClawHub

From this repo root:

1. Log in: `clawhub login` (or `clawhub login --token <token>`)
2. Publish the skill:

```bash
clawhub publish ./dokku --slug dokku --name "Dokku" --version 1.0.0 --changelog "Initial release." --tags latest
```

After that, anyone can install with: `clawhub install dokku`.

## Updating the skill

1. Edit section files under `dokku/<namespace>/commands.md` or `dokku/SKILL.md`
2. Bump version in `CHANGELOG.md`
3. Publish: `clawhub publish ./dokku --slug dokku --name "Dokku" --version x.y.z --changelog "..." --tags latest`
4. Users upgrade with: `clawhub update dokku`

## License

MIT

### apps/commands.md

# Apps commands

All `dokku apps:*` subcommands. Run on the Dokku host (SSH or local).

## apps:create

Create a new app.

```bash
dokku apps:create <app>
```

Example:

```bash
dokku apps:create node-js-app
```

## apps:destroy

Permanently destroy an app and all add-ons. Prompts for app name unless `--force`.

```bash
dokku apps:destroy <app>
dokku --force apps:destroy <app>
```

## apps:list

List all apps.

```bash
dokku apps:list
dokku --quiet apps:list   # one per line, no extra output
```

## apps:exists

Check if an app exists. Exits 0 if exists, non-zero otherwise. Useful for CI/CD.

```bash
dokku apps:exists <app>
```

## apps:rename

Rename an app. App must have been deployed at least once. Preserves config; rebuilds and deploys the new app. Update git remote on your machine: `git remote set-url dokku dokku@<host>:<new-app>`.

```bash
dokku apps:rename <old-app> <new-app>
dokku apps:rename --skip-deploy <old-app> <new-app>
```

## apps:clone

Clone an existing app. App must have been deployed at least once. Config is preserved; custom domains and SSL certs are not copied.

```bash
dokku apps:clone <old-app> <new-app>
dokku apps:clone --skip-deploy <old-app> <new-app>
dokku apps:clone --ignore-existing <old-app> <new-app>
```

## apps:lock

Lock an app for deployment (prevents new deploys).

```bash
dokku apps:lock <app>
```

## apps:unlock

Remove deploy lock. Does not stop in-progress deploys.

```bash
dokku apps:unlock <app>
```

## apps:locked

Check if an app is locked. Exits non-zero if no lock.

```bash
dokku apps:locked <app>
```

## apps:report

Display report about one or all apps. Use flags to output a single value (e.g. `--app-dir`).

```bash
dokku apps:report
dokku apps:report <app>
dokku apps:report <app> --app-dir
```

### certs/commands.md

# Certs commands

All `dokku certs:*` subcommands. Manage SSL/TLS certificates for apps.

## certs:add

Add a certificate and key for an app. Certificate is associated with the app's domains.

```bash
dokku certs:add <app> <cert.pem> <key.pem>
dokku certs:add <app> < fullchain.pem < privkey.pem
```

## certs:remove

Remove certificate for an app.

```bash
dokku certs:remove <app>
```

## certs:generate

Generate a self-signed certificate for an app (development only).

```bash
dokku certs:generate <app>
dokku certs:generate <app> <domain>
```

## certs:update

Update certificate for an app (e.g. after renewal).

```bash
dokku certs:update <app> <cert.pem> <key.pem>
```

## certs:report

Display cert report for one or all apps.

```bash
dokku certs:report
dokku certs:report <app>
```

## Letsencrypt plugin

For automated SSL, install the optional letsencrypt plugin:

```bash
sudo dokku plugin:install https://github.com/dokku/dokku-letsencrypt.git
dokku letsencrypt:set --global email your@email.com
dokku domains:set <app> <app>.your.domain.com
dokku letsencrypt:enable <app>
dokku letsencrypt:cron-job --add
```

### cleanup/commands.md

# Cleaning up Dokku and containers

How to free disk space and remove unused apps, containers, and images. Reference: Docker [Prune unused objects](https://docs.docker.com/engine/reference/commandline/system_prune/), Dokku discussions.

## Removing an app

To remove a single app and its add-ons:

```bash
dokku apps:destroy <app>
# Prompts for app name; use --force to skip:
dokku --force apps:destroy <app>
```

This unlinks services and removes app config; linked services (e.g. Postgres) keep their data unless removed separately.

## Docker prune (containers and images)

Run on the Dokku host. These affect **all** Docker objects, not just Dokku apps; use with care.

### System prune (containers, networks, dangling images, build cache)

```bash
sudo docker system prune
sudo docker system prune -f   # skip confirmation
```

### Remove unused images (including non-dangling)

```bash
sudo docker system prune -a
sudo docker system prune -a -f
```

### Include anonymous volumes

```bash
sudo docker system prune -a --volumes -f
```

### Prune by type

```bash
sudo docker container prune -f   # stopped containers
sudo docker image prune -f      # dangling images only
sudo docker image prune -a -f   # all unused images
sudo docker volume prune -f     # unused volumes
sudo docker builder prune -f    # build cache
```

Filter by age, e.g. older than 24 hours:

```bash
sudo docker image prune -a --filter "until=24h" -f
```

## Dokku automatic builder prune

As of Dokku **0.35.0**, the platform runs `docker builder prune` once daily at **4:05am** server time to remove build cache. No manual command needed for routine build-cache cleanup.

## Optional: dokku-nuke plugin

For **aggressive** cleanup (e.g. wipe everything): the community plugin [dokku-nuke](https://github.com/dokku-community/dokku-nuke) stops all running containers and deletes all containers and images. Use only when you intend to remove all apps and images from the host.

```bash
sudo dokku plugin:install https://github.com/dokku-community/dokku-nuke.git
# Then run per plugin docs (destructive).
```

Prefer `dokku apps:destroy` and `docker system prune` for normal cleanup.

### config/commands.md

# Config commands

All `dokku config:*` subcommands. Manage app environment variables.

## config (show)

Display environment variables for an app.

```bash
dokku config <app>
```

## config:get

Display a specific environment variable.

```bash
dokku config:get <app> <KEY>
```

## config:set

Set one or more environment variables. Triggers rebuild/release by default.

```bash
dokku config:set <app> KEY1=value1 KEY2=value2
dokku config:set --no-restart <app> KEY=value
```

## config:unset

Unset one or more environment variables.

```bash
dokku config:unset <app> KEY1 KEY2
```

## config:set:file

Set environment variables from a file (e.g. `.env`). One KEY=VALUE per line.

```bash
dokku config:set:file <app> <path>
```

## config:export

Export config to format (e.g. env, shell). Useful for backups or CI.

```bash
dokku config:export <app>
dokku config:export <app> --format env
```

## config:report

Display config report for one or all apps.

```bash
dokku config:report <app>
dokku config:report
```

### domains/commands.md

# Domains commands

All `dokku domains:*` subcommands. Manage app and global domain names.

## domains:add

Add domain(s) to an app.

```bash
dokku domains:add <app> <domain> [<domain> ...]
```

## domains:remove

Remove domain(s) from an app.

```bash
dokku domains:remove <app> <domain> [<domain> ...]
```

## domains:set

Set all domains for an app (replaces existing).

```bash
dokku domains:set <app> <domain> [<domain> ...]
```

## domains:clear

Clear all custom domains for an app.

```bash
dokku domains:clear <app>
```

## domains:reset

Delete all app domains and apply global-configured domains to the app.

```bash
dokku domains:reset <app>
```

## domains:enable

Enable VHOST support for an app (or all with `--all`).

```bash
dokku domains:enable <app>
dokku domains:enable --all
```

## domains:disable

Disable VHOST support for an app (or all with `--all`).

```bash
dokku domains:disable <app>
dokku domains:disable --all
```

## domains:set-global

Set global domain name(s) used as default TLD for all apps.

```bash
dokku domains:set-global <domain> [<domain> ...]
# Examples:
dokku domains:set-global dokku.me
dokku domains:set-global 10.0.0.2
dokku domains:set-global 10.0.0.2.sslip.io
```

## domains:add-global

Add global domain name(s).

```bash
dokku domains:add-global <domain> [<domain> ...]
```

## domains:remove-global

Remove global domain name(s).

```bash
dokku domains:remove-global <domain> [<domain> ...]
```

## domains:clear-global

Clear all global domain names.

```bash
dokku domains:clear-global
```

## domains:report

Display domains report for one or all apps. Use flags for single values (e.g. `--domains-app-enabled`).

```bash
dokku domains:report
dokku domains:report <app>
dokku domains:report --global
```

### git/commands.md

# Git / deploy commands

Git repository and deployment. Deploy via `git push` or from a Docker image.

## git:from-image

Initialize or update an app repository from a Docker image.

```bash
dokku git:from-image <app> <docker-image>
dokku git:from-image --force <app> <docker-image>
```

Example:

```bash
dokku git:from-image node-js-app my-registry/node-js-getting-started:latest
```

## git:set

Set or clear git properties for an app (e.g. deploy branch).

```bash
dokku git:set <app> deploy-branch <branch>
dokku git:set <app> deploy-branch    # clear
```

## git:sync

Clone or fetch an app from a remote git repository.

```bash
dokku git:sync <app> <remote-url>
```

## git:initialize

Manually initialize git repository for an app (normally created on first push).

```bash
dokku git:initialize <app>
```

## Deploy via git push

From your local machine:

```bash
git remote add dokku dokku@<host>:<app-name>
git push dokku <branch>:master
# or if deploy-branch is set to main:
git push dokku main
```

Remote username must be `dokku`. Use `ssh://dokku@<host>:<app-name>` if your tool needs a full URL.

## Changing deploy branch

On Dokku host:

```bash
dokku git:set <app> deploy-branch main
```

Then push: `git push dokku main`.

### install/commands.md

# Installing Dokku

How to install Dokku on a server. Reference: [dokku.com/docs/getting-started/installation](https://dokku.com/docs/getting-started/installation).

## System requirements

- **OS:** Ubuntu 22.04/24.04 or Debian 11+ x64
- **Arch:** AMD64 (x86_64) or arm64 (armv8)
- **Memory:** Minimum 1GB for Docker scheduler (or add swap). K3s scheduler: 2GB per node.
- **Domain:** Optional but recommended (A record or wildcard to server IP).

## Bootstrap install (recommended)

Install the latest stable version (replace `v0.37.5` with desired tag from [releases](https://github.com/dokku/dokku/releases)):

```bash
wget -NP . https://dokku.com/install/v0.37.5/bootstrap.sh
sudo DOKKU_TAG=v0.37.5 bash bootstrap.sh
```

Installation takes about 5–10 minutes. Then configure SSH and domain.

## Post-install setup

### Add SSH key

```bash
cat ~/.ssh/authorized_keys | sudo dokku ssh-keys:add admin
```

### Set global domain

```bash
# Use a domain with A record pointing at your server
dokku domains:set-global dokku.me

# Or use server IP
dokku domains:set-global 10.0.0.2

# Or use sslip.io for subdomain support (e.g. 10.0.0.2.sslip.io)
dokku domains:set-global 10.0.0.2.sslip.io
```

## Alternative installation methods

- **Debian package (manual):** Step-by-step with debconf. See [dokku.com/docs/getting-started/install/debian](https://dokku.com/docs/getting-started/install/debian).
- **Advanced installation:** From source, unattended install, provider-specific (DigitalOcean, DreamHost, Azure). See [dokku.com/docs/getting-started/advanced-installation](https://dokku.com/docs/getting-started/advanced-installation).
- **Docker scheduler vs K3s:** Bootstrap defaults to Docker; K3s is an option for multi-node. See docs for your target setup.

## Verify

```bash
dokku version
dokku apps:list
```

### logs/commands.md

# Logs commands

View and manage application and deploy logs.

## logs

Display recent log output for an app.

```bash
dokku logs <app>
dokku logs -t <app>          # follow (tail)
dokku logs -n 100 <app>      # last N lines
dokku logs -p web <app>      # specific process type
dokku logs -q <app>          # quiet (raw, no colors/timestamps)
```

## logs:failed

Show logs from the last failed deploy.

```bash
dokku logs:failed <app>
```

## logs:set

Set log properties (e.g. max size for Docker log driver).

```bash
dokku logs:set <app> max-size 10m
```

## logs:report

Display logs report for one or all apps.

```bash
dokku logs:report
dokku logs:report <app>
```

## logs:vector-\*

If Vector logging plugin is installed, additional `logs:vector-*` subcommands may be available for log shipping.

### network/commands.md

# Network commands

All `dokku network:*` subcommands. Manage network configuration for apps and the host.

## network:report

Display network report for one or all apps. Use flags for single values.

```bash
dokku network:report
dokku network:report <app>
dokku network:report --global
```

## network:set

Set network property for an app (e.g. bind-all-interfaces).

```bash
dokku network:set <app> bind-all-interfaces true
dokku network:set <app> bind-all-interfaces false
```

## network:set-global

Set global network property.

```bash
dokku network:set --global <key> <value>
```

## Common properties

- **bind-all-interfaces** — Bind app to all interfaces (0.0.0.0). Useful when not using a reverse proxy or for custom networking.

## Proxy plugin

Port mapping and proxy behavior are often managed by the proxy plugin (e.g. `dokku proxy:ports-set`, `dokku proxy:enable`). See proxy/nginx docs for request routing.

### nginx/commands.md

# Nginx commands

All `dokku nginx:*` subcommands. Apply when using the default nginx proxy plugin.

## nginx:build-config

Rebuild nginx configuration for an app (or all apps).

```bash
dokku nginx:build-config <app>
dokku nginx:build-config --global
```

## nginx:show-config

Display current nginx config for an app.

```bash
dokku nginx:show-config <app>
```

## nginx:set

Set nginx property for an app (e.g. bind-address-ipv4, bind-address-ipv6, hsts, hsts-max-age).

```bash
dokku nginx:set <app> <key> <value>
dokku nginx:set <app> <key>    # clear
```

## nginx:validate-config

Validate nginx configuration for an app.

```bash
dokku nginx:validate-config <app>
```

## nginx:access-logs

View nginx access logs. Use `-t` to follow.

```bash
dokku nginx:access-logs <app>
dokku nginx:access-logs -t <app>
```

## nginx:error-logs

View nginx error logs. Use `-t` to follow.

```bash
dokku nginx:error-logs <app>
dokku nginx:error-logs -t <app>
```

### plugin/commands.md

# Plugin commands

All `dokku plugin:*` subcommands. Manage Dokku plugins (install, update, list).

## plugin:list

List active plugins and versions.

```bash
dokku plugin:list
```

## plugin:install

Download and install a plugin. Usually requires root/sudo.

```bash
sudo dokku plugin:install <url>
# Example:
sudo dokku plugin:install https://github.com/dokku/dokku-postgres.git
```

## plugin:update

Update named plugin(s) to latest. Omit name to update all.

```bash
dokku plugin:update [<plugin> ...]
```

## plugin:uninstall

Uninstall a plugin.

```bash
sudo dokku plugin:uninstall <plugin>
```

## plugin:enable

Enable a previously disabled plugin.

```bash
dokku plugin:enable <plugin>
```

## plugin:disable

Disable a plugin (keeps installed, stops it from running).

```bash
dokku plugin:disable <plugin>
```

## plugin:trigger

Trigger an arbitrary plugin hook (advanced; for plugin development or scripting).

```bash
dokku plugin:trigger <trigger> [args...]
```

### ps/commands.md

# Process (ps) commands

All `dokku ps:*` subcommands. Manage app containers and scaling.

## ps:scale

Get or set process counts. Multiple process types can be scaled at once.

```bash
dokku ps:scale <app>                    # show current
dokku ps:scale <app> web=1
dokku ps:scale <app> web=1 worker=2
dokku ps:scale --skip-deploy <app> web=1
```

## ps:rebuild

Rebuild an app from source (no new git push).

```bash
dokku ps:rebuild <app>
dokku ps:rebuild --all
dokku ps:rebuild --all --parallel 2
dokku ps:rebuild --all --parallel -1    # use CPU count
```

## ps:restart

Restart an app or a specific process type.

```bash
dokku ps:restart <app>
dokku ps:restart <app> web
dokku ps:restart --all
dokku ps:restart --all --parallel 2
```

## ps:start

Start stopped containers. No-op if already running.

```bash
dokku ps:start <app>
dokku ps:start --all
dokku ps:start --all --parallel 2
```

## ps:stop

Stop all containers for an app. Results in 502 from proxy until started again.

```bash
dokku ps:stop <app>
dokku ps:stop --all
dokku ps:stop --all --parallel 2
```

## ps:restore

Start previously running apps (e.g. after server reboot). Usually triggered by Dokku init; can be run manually.

```bash
dokku ps:restore <app>
dokku ps:restore
```

## ps:set

Set or clear ps properties for an app (e.g. stop-timeout, procfile-path, restart-policy).

```bash
dokku ps:set <app> stop-timeout 60
dokku ps:set <app> stop-timeout        # clear (use default)
dokku ps:set --global stop-timeout 60
dokku ps:set <app> procfile-path .dokku/Procfile
dokku ps:set <app> restart-policy always
dokku ps:set <app> restart-policy on-failure:20
```

Restart policy options: `always`, `no`, `unless-stopped`, `on-failure`, `on-failure:N`.

## ps:inspect

Display sanitized `docker inspect` output for an app's containers (safe for sharing; env vars stripped).

```bash
dokku ps:inspect <app>
```

## ps:report

Display process report for one or all apps. Use flags for single values (e.g. `--deployed`).

```bash
dokku ps:report
dokku ps:report <app>
dokku ps:report <app> --deployed
```

### run/commands.md

# Run commands

One-off and background process execution in the app environment.

## run

Run a one-off command in a new container. Waits for completion.

```bash
dokku run <app> <cmd> [args...]
dokku run <app> --env KEY=value <cmd>
dokku run --no-tty <app> <cmd>
dokku run --rm <app> <cmd>   # remove container after run
```

Example:

```bash
dokku run node-js-app bundle exec rake db:migrate
```

## run:detached

Run a command in the background. Returns immediately with container ID.

```bash
dokku run:detached <app> <cmd> [args...]
dokku run --detach <app> <cmd> [args...]
```

Use for long-running tasks (e.g. installs, migrations) so the agent does not block. Optionally pass `--env`, `--no-tty`, `--ttl-seconds` (default 24h).

## Agent-side backgrounding

For long-running deploy or install steps **from the agent**, run the shell command via the exec tool with:

- `background: true` — start in background immediately, or
- Short `yieldMs` — auto-background after a few seconds.

Then use the process tool to poll or read logs as needed.

### storage/commands.md

# Storage commands

All `dokku storage:*` subcommands. Manage persistent volumes (bind mounts) for apps.

## storage:list

List storage mounts for an app (or all apps).

```bash
dokku storage:list <app>
dokku storage:list
```

## storage:mount

Mount a host path into the app container. Format: `host_path:container_path`.

```bash
dokku storage:mount <app> /host/path:/app/data
```

Multiple mounts can be added. Changes take effect on next deploy/restart.

## storage:unmount

Remove a storage mount.

```bash
dokku storage:unmount <app> /host/path:/app/data
```

## storage:report

Display storage report for one or all apps.

```bash
dokku storage:report
dokku storage:report <app>
```

## Notes

- Host path must exist on the Dokku server.
- Use for persistent data (e.g. uploads, SQLite, cache). Container filesystem is ephemeral across deploys.

### upgrade/commands.md

# Upgrading Dokku

How to upgrade Dokku. **Always check migration guides** for each version between your current and target version. Reference: [dokku.com/docs/getting-started/upgrading](https://dokku.com/docs/getting-started/upgrading).

## Migration guides

Before upgrading, read the migration guides for every version you are jumping over:

- [Upgrading to 0.35](https://dokku.com/docs/appendices/0.35.0-migration-guide/)
- [Upgrading to 0.34](https://dokku.com/docs/appendices/0.34.0-migration-guide/)
- [Upgrading to 0.33](https://dokku.com/docs/appendices/0.33.0-migration-guide/)
- [Upgrading to 0.32](https://dokku.com/docs/appendices/0.32.0-migration-guide/)
- [Upgrading to 0.31](https://dokku.com/docs/appendices/0.31.0-migration-guide/)
- [Upgrading to 0.30](https://dokku.com/docs/appendices/0.30.0-migration-guide/)
- [Upgrading to 0.29](https://dokku.com/docs/appendices/0.29.0-migration-guide/)
- … and older versions: [dokku.com/docs/appendices](https://dokku.com/docs/appendices/)

Check current version: `dokku version`. If your version is **pre-0.3.0**, a fresh install on a new server is recommended instead of upgrading.

## Before upgrading

If you will update Docker or the herokuish package at the same time, stop all apps before upgrading and rebuild after.

**0.22.0 and newer:**

```bash
dokku ps:stop --all
```

**0.11.4–0.21.4:**

```bash
dokku ps:stopall
```

**0.8.1–0.11.3:**

```bash
dokku --quiet apps:list | xargs -L1 dokku ps:stop
```

**Older than 0.8.1:**

```bash
dokku --quiet apps | xargs -L1 dokku ps:stop
```

If only the `dokku` package is being upgraded (no Docker/herokuish change), stopping is optional.

## Upgrade methods

### Using dokku-update (recommended)

`dokku-update` automates many upgrade steps. It does **not** support upgrading to a specific version; use apt for that.

```bash
# Install (if not already)
sudo apt-get update
sudo apt-get install dokku-update

# Run upgrade
sudo dokku-update
```

### Using apt

If Dokku was installed via `bootstrap.sh` or `apt-get install dokku`:

```bash
sudo apt-get update
sudo apt-get --no-install-recommends install dokku herokuish sshcommand plugn gliderlabs-sigil dokku-update dokku-event-listener

# Or upgrade everything:
sudo apt-get upgrade
```

To upgrade to a **specific version** (version without `v` prefix):

```bash
sudo apt-get install dokku=0.37.5
```

### From source

Only if you originally installed from source:

```bash
cd ~/dokku
git pull --tags origin master
sudo DOKKU_BRANCH=master make install
```

## After upgrading

Rebuild apps to pick up new buildpacks and runtime changes:

```bash
dokku ps:rebuild --all
```

If apps were deployed via tags/tar, rebuild each app individually: `dokku ps:rebuild <app>`.

## Security updates

- Follow [@dokku](https://twitter.com/dokku) for security-related updates.
- Enable unattended upgrades for the OS (Debian/Ubuntu) and keep Docker updated per [Docker documentation](https://docs.docker.com/).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "akhil-naidu",
  "slug": "dokku",
  "displayName": "dokku",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1769901387508,
    "commit": "https://github.com/clawdbot/skills/commit/89f11101976974fcd45edbb5d910822d31472c79"
  },
  "history": []
}
```

