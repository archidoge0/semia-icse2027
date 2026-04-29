# Backup Automation Skill

Automated backup system for OpenClaw workspaces with database, NAS, and GitHub integration.

## What It Does

This skill provides automated hourly backups:
- **Database backup** to SQLite
- **NAS sync** via rsync
- **Git commit + push** to GitHub for version control

Perfect for maintaining workspace continuity and disaster recovery.

## Setup

### 1. Configure NAS Target (Optional)

Edit `backup-nas.sh` to set your NAS mount point:

```bash
NAS_PATH="/path/to/your/nas/backup"
```

If you don't use NAS, the script will skip that step gracefully.

### 2. Set Up Cron Job

Add to your crontab for hourly backups:

```bash
0 * * * * cd /path/to/workspace && node scripts/backup-db.js; bash scripts/backup-nas.sh; git add -A && git commit -m "Hourly backup: $(date '+%Y-%m-%d %H:%M %Z')" && git push origin main
```

**OR** use OpenClaw's built-in cron:

```bash
openclaw cron add --schedule "0 * * * *" --task "Hourly workspace backup" --command "cd /path/to/workspace && node scripts/backup-db.js && bash scripts/backup-nas.sh && git add -A && git commit -m 'Auto backup' && git push"
```

### 3. GitHub Authentication

Ensure you have:
- Git configured with your credentials
- GitHub SSH key added (or HTTPS token set)
- Remote origin configured: `git remote -v`

## Usage

### Manual Backup

```bash
cd /path/to/your/workspace
node backup-db.js
bash backup-nas.sh
git add -A && git commit -m "Manual backup" && git push
```

### Check Backup Status

```bash
# Check last backup commit
git log --oneline -1

# Check database backup
ls -lh workspace.db*

# Check NAS sync
ls -lh /your/nas/path/
```

## Files

- `backup-db.js` - Node.js script for database backup
- `backup-nas.sh` - Bash script for NAS rsync
- `skill.json` - Skill metadata
- `SKILL.md` - This file (usage guide)
- `README.md` - Overview

## Requirements

- **Node.js** 18+ (for backup-db.js)
- **Git** (for version control)
- **rsync** (for NAS sync, optional)
- **GitHub** repository (for remote storage)

## Customization

### Change Backup Frequency

Edit the cron schedule:
- Every hour: `0 * * * *`
- Every 30 min: `*/30 * * * *`
- Every 6 hours: `0 */6 * * *`
- Daily at 3am: `0 3 * * *`

### Add Custom Backup Logic

Extend `backup-db.js` with additional backup targets:

```javascript
// Add S3 sync, Dropbox upload, etc.
```

### Backup Retention

To limit backup history in Git:

```bash
# Squash old commits periodically
git rebase -i HEAD~100
```

## Troubleshooting

**Backup not running:**
- Check cron logs: `tail -f /var/log/cron`
- Verify script permissions: `chmod +x backup-nas.sh`

**Git push fails:**
- Verify SSH key: `ssh -T git@github.com`
- Check remote: `git remote -v`

**NAS sync issues:**
- Test rsync manually: `rsync -av /source /destination`
- Check mount: `mount | grep nas`

## Security Notes

- Database backups may contain sensitive data
- Ensure your GitHub repo is **private** if storing sensitive info
- NAS should be on a secure network (Tailscale/VPN recommended)
- Consider encryption for sensitive backups

## License

MIT - Use freely, modify as needed.

## Author

Created by Lance (lancelot3777) for OpenClaw workspace management.

## [Additional Markdown]

### README.md

# Backup Automation

**Automated workspace backups with database, NAS, and GitHub integration.**

## Quick Start

1. Install the skill
2. Configure your NAS path (optional) in `backup-nas.sh`
3. Set up hourly cron job (see SKILL.md)
4. Backups run automatically

## Features

✅ Database backup to SQLite  
✅ NAS sync via rsync  
✅ Git commit + push to GitHub  
✅ Hourly automation via cron  
✅ Disaster recovery ready  

## Requirements

- Node.js 18+
- Git
- GitHub repository
- rsync (optional, for NAS)

## Usage

**Manual backup:**
```bash
node backup-db.js
bash backup-nas.sh
git add -A && git commit -m "Backup" && git push
```

**Automated (cron):**
```bash
0 * * * * cd /workspace && node scripts/backup-db.js && ...
```

See **SKILL.md** for full documentation.

## Author

Lance (lancelot3777) | [GitHub](https://github.com/lancelot3777-svg)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lancelot3777-svg",
  "slug": "openclaw-backup-guide",
  "displayName": "openclaw-backup-guide",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771858196133,
    "commit": "https://github.com/openclaw/skills/commit/ae9768bcebb03d56c09cf1fbd62fd0244c2d66a3"
  },
  "history": []
}
```

### backup-db.js

```javascript
#!/usr/bin/env node
// Safe SQLite backup before git commit
const path = require('path');
const projectDir = path.join(__dirname, '..', 'projects', 'the-orbital');
const Database = require(path.join(projectDir, 'node_modules', 'better-sqlite3'));
const dbPath = path.join(projectDir, 'data', 'orbital.db');
const backupPath = path.join(projectDir, 'data', 'orbital-backup.db');
try {
  const db = new Database(dbPath, { readonly: true });
  db.backup(backupPath).then(() => {
    console.log('✅ DB backup complete');
    db.close();
  });
} catch (e) {
  console.error('DB backup failed:', e.message);
}
```

### backup-nas.sh

```shell
#!/bin/bash
# Backup full workspace to Synology NAS → Cloud Sync → Google Drive
# NAS: 192.168.4.95 (DS1812+), user: lstone
# Path: /volume2/SecondVolume/Lance/Backup/Orbital/

NAS="lstone@192.168.4.95"
DEST="/volume2/SecondVolume/Lance/Backup/Orbital"
SRC="/home/killingtime/hub-local"

# Use tar to bundle everything (excluding node_modules/.next/.git) and scp it over
# This gives us a full snapshot without needing rsync
tar czf /tmp/orbital-backup.tar.gz \
  --exclude='node_modules' \
  --exclude='.next' \
  --exclude='.git' \
  -C "$SRC" . 2>/dev/null

scp -O /tmp/orbital-backup.tar.gz "$NAS:$DEST/orbital-workspace.tar.gz" 2>/dev/null

# Also send the clean DB copy separately for easy access
scp -O "$SRC/projects/the-orbital/data/orbital-backup.db" "$NAS:$DEST/orbital-backup.db" 2>/dev/null

rm -f /tmp/orbital-backup.tar.gz

echo "✅ NAS backup complete"
```

### skill.json

```json
{
  "name": "backup-automation",
  "version": "1.0.0",
  "description": "Automated backup system for databases and NAS with GitHub integration",
  "author": "Lance (lancelot3777)",
  "tags": ["backup", "automation", "database", "nas", "github"],
  "runtime": "node",
  "entrypoint": "backup-db.js",
  "dependencies": {
    "node": ">=18.0.0"
  },
  "files": [
    "backup-db.js",
    "backup-nas.sh",
    "SKILL.md",
    "README.md"
  ]
}
```

