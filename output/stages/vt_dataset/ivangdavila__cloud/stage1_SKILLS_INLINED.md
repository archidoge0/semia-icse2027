---
name: Cloud
description: "Choose, organize, sync, share, and back up personal files across iCloud, Google Drive, Dropbox, and OneDrive."
---

## Triggers

Activate on: iCloud full, cloud storage, backup photos, sync between devices, share folder, Google Drive help, Dropbox issues, "where are my files", storage plan comparison.

## Scope

This skill covers **consumer cloud storage** — the services regular people use for photos, documents, and backups.

**Not this skill:** AWS, Azure, S3 buckets, VPS, Docker, APIs → use `infrastructure`, `s3`, or `server`.

## Quick Service Picker

| Your devices | Best fit | Why |
|--------------|----------|-----|
| iPhone + Mac | iCloud | Native integration, seamless |
| Android + Chrome | Google Drive | Included with Gmail, auto photo backup |
| Windows PC | OneDrive | Built into Windows, Office integration |
| Mixed devices | Dropbox | Works equally well everywhere |

For detailed pricing and features, see `services.md`.

## Common Confusions

| What you think | What's actually happening |
|----------------|---------------------------|
| "I deleted it from my phone and now it's gone from my laptop" | Sync works as designed — one file, everywhere |
| "iCloud storage full but my phone has space" | Phone storage ≠ iCloud storage |
| "My photos are duplicated everywhere" | Multiple services backing up the same camera roll |
| "I pay for 3 cloud services" | Pick one primary, cancel the rest |

## Storage Full — What to Do

1. **Check what's using space** — Photos usually dominate
2. **Empty trash** — Deleted files count until trash is emptied
3. **Disable duplicate backups** — Pick one photo backup service
4. **Offload old files** — Move archives to external drive

For service-specific cleanup steps, see `cleanup.md`.

## Backup Strategy

- **3-2-1 rule:** 3 copies, 2 different media, 1 offsite
- **Cloud counts as offsite** — but also keep a local backup
- **Check backup status monthly** — don't assume it's working

What to back up and what NOT to store in cloud: see `backup.md`.

## Sharing Files

| Need | Method |
|------|--------|
| Quick share with anyone | Link (set expiration) |
| Ongoing family access | Shared folder |
| Sensitive documents | Don't use cloud, or encrypt first |

Step-by-step per service: see `sharing.md`.

## Security Basics

- **Enable 2FA** on all cloud accounts
- **Review shared links** quarterly — revoke old ones
- **Don't store unencrypted:** passwords, IDs, financial documents

## [Additional Markdown]

### backup.md

# Cloud Backup Strategy

## The 3-2-1 Rule

- **3** copies of important files
- **2** different storage types (cloud + local drive)
- **1** offsite copy (cloud counts)

Cloud is convenient but not bulletproof. A local backup protects against account lockouts, service shutdowns, or accidental deletion that syncs everywhere.

## What to Back Up

### High Priority (irreplaceable)
- Photos and videos (family memories)
- Important documents (tax returns, contracts, IDs)
- Creative work (writing, art, music you've created)
- Financial records

### Medium Priority (painful to recreate)
- Work documents
- School/research materials
- Downloaded purchases (PDFs, ebooks)
- App data you care about

### Low Priority (easily replaceable)
- Downloaded media you can re-download
- Old software installers
- Cache and temporary files

## What NOT to Store in Cloud (Unencrypted)

- **Passwords** — use a password manager instead
- **Bank account details** — too risky
- **ID scans** (passport, driver's license) — identity theft risk
- **Medical records** — privacy concern
- **Anything you'd be embarrassed to leak** — assume employees can see it

If you must store sensitive documents, encrypt them first (use a password-protected ZIP at minimum).

## Photo Backup Setup

**Pick ONE service:**
- iPhone users → iCloud Photos
- Android users → Google Photos
- Cross-platform → Google Photos or Dropbox

**Disable the others.** Multiple services = duplicates everywhere.

**Settings to enable:**
- Auto-upload over WiFi
- Optimize device storage (keeps originals in cloud, smaller versions on phone)

**Monthly check:**
- Open Photos app
- Scroll to bottom — should show "X photos, backed up"
- If not synced, check WiFi/settings

## Document Backup

**Desktop sync** (recommended):
- iCloud Drive, Google Drive, or OneDrive can sync your Desktop/Documents folders
- Every file you save is automatically backed up
- Works on Mac and Windows

**Gotcha:** If you disable sync later, files may be removed from cloud. Download first.

## Backup Checklist

- [ ] Photos auto-uploading to ONE service
- [ ] Documents folder syncing to cloud
- [ ] External hard drive backup (monthly is fine)
- [ ] 2FA enabled on all cloud accounts
- [ ] Verified backup works — can you access from another device?

## Recovery Test

Twice a year, pretend your phone/laptop is gone:

1. Log into cloud service from a different device
2. Find a specific photo from 6 months ago
3. Find a specific document you need
4. If you can't find them, your backup isn't working

### cleanup.md

# Freeing Up Cloud Storage

## iCloud

1. **Check usage:** Settings → [Your Name] → iCloud → Manage Storage
2. **Photos usually dominate:** 
   - Delete blurry/duplicate photos
   - Empty "Recently Deleted" album
3. **Old backups:** Delete backups of devices you no longer own
4. **Messages:** iCloud stores all iMessage history. Delete old conversations or turn off Messages in iCloud.
5. **App data:** Some apps store gigabytes. Review and delete unused app data.

**Nuclear option:** Settings → iCloud → Photos → turn off, delete from iCloud (keep on device), then re-enable with "Optimize Storage"

## Google Drive

1. **Check usage:** drive.google.com/settings/storage
2. **Remember:** Storage is shared with Gmail and Photos
3. **Find large files:** drive.google.com → Storage → click to sort by size
4. **Gmail attachments count:** Search `has:attachment larger:10M` in Gmail, delete old emails
5. **Google Photos:** photos.google.com → Trash → Empty
6. **Shared files don't count** — but files in your Trash do

**Quick win:** drive.google.com/drive/quota shows exactly what's using space

## Dropbox

1. **Check usage:** dropbox.com → Settings → Plan
2. **Deleted files:** dropbox.com → Deleted files → Permanently delete
3. **Shared folders:** Leaving a shared folder frees space
4. **Camera uploads:** Check if you're duplicating with another service
5. **Old file versions:** Contact support to purge version history if desperate

## OneDrive

1. **Check usage:** onedrive.com → Settings → Options → Manage Storage
2. **Recycle bin:** Files stay 93 days. Empty it.
3. **PC folders backup:** If enabled, Desktop/Documents/Pictures sync. Lots of hidden files.
4. **Shared libraries:** Work vs personal can be confusing. Check both.

## General Tips

- **Empty trash everywhere** — deleted ≠ gone until trash is emptied
- **Disable duplicate backups** — don't let Google Photos AND iCloud back up the same photos
- **Check "Recently Deleted"** on all services — files linger 30 days
- **Large files hide in random places** — use each service's storage analyzer
- **App data sneaks up** — WhatsApp backups, app caches, etc.

## When to Upgrade vs Clean

**Upgrade if:**
- You've cleaned and still need more
- Your time is worth more than $3/month
- You have important data that needs protection

**Clean if:**
- You're storing junk you'll never look at again
- You have duplicate backups running
- You haven't reviewed in over a year

### services.md

# Cloud Services Comparison

## Pricing (2024-2025)

| Service | Free | Paid tiers |
|---------|------|------------|
| iCloud | 5 GB | 50 GB ($1), 200 GB ($3), 2 TB ($10), 6/12 TB (family) |
| Google Drive | 15 GB (shared with Gmail) | 100 GB ($2), 200 GB ($3), 2 TB ($10) |
| Dropbox | 2 GB | Plus 2 TB ($12), Family 2 TB ($17) |
| OneDrive | 5 GB | 100 GB ($2), Microsoft 365 1 TB ($7/mo or $70/yr) |

## Feature Comparison

| Feature | iCloud | Google Drive | Dropbox | OneDrive |
|---------|--------|--------------|---------|----------|
| Photo auto-backup | ✅ | ✅ | ✅ | ✅ |
| Offline access | ✅ | ✅ | ✅ | ✅ |
| File versioning | 30 days | 30 days (100 versions) | 30-180 days | 30 days |
| Native on Windows | ❌ | ✅ | ✅ | ✅ |
| Native on Mac | ✅ | ✅ | ✅ | ✅ |
| Office integration | Pages/Numbers | Google Docs | Paper | Word/Excel |

## Best For

**iCloud**
- Apple ecosystem users (iPhone + Mac)
- People who want zero setup — just works
- Family Sharing with other Apple users

**Google Drive**
- Gmail users (storage is shared)
- Android phone owners
- Google Docs/Sheets power users
- Those who need more free storage (15 GB)

**Dropbox**
- Cross-platform users (Windows + Mac + Android + iOS)
- People who need reliable sync (historically the best)
- Teams that need simple file sharing

**OneDrive**
- Windows users
- Microsoft 365 subscribers (you already have 1 TB)
- People who work with Word/Excel daily

## Switching Services

**Download everything first:**
- iCloud: icloud.com → Select all → Download
- Google Drive: takeout.google.com → Drive
- Dropbox: dropbox.com → Download folder
- OneDrive: onedrive.com → Download folder

**Then upload to new service.** Don't try to sync between services — download locally first.

## Hidden Gotchas

- **Google:** 15 GB includes Gmail and Photos. Heavy email users fill up fast.
- **iCloud:** macOS/iOS backups count against quota. Check Settings → iCloud → Manage.
- **Dropbox:** Free tier has device limits (3 devices).
- **OneDrive:** Personal vs work accounts can get confusing. Check which you're signed into.

### sharing.md

# Sharing Files in the Cloud

## Quick Reference

| Situation | Best approach |
|-----------|---------------|
| Send a file once to anyone | Share link (with expiration) |
| Collaborate on a document | Shared folder or live doc |
| Family photo sharing | Shared album or folder |
| Send to someone who's not tech-savvy | Email attachment (under 25 MB) |
| Sensitive document | Don't share via cloud, or encrypt first |

## iCloud

**Share a file/folder:**
1. Find file in Files app or iCloud.com
2. Tap Share → Share File/Folder
3. Choose: "Anyone with the link" or "Only people you invite"
4. Set permissions: "Can make changes" or "View only"

**Shared Album (photos):**
1. Photos app → Albums → Create Shared Album
2. Add people by email/phone
3. They can add photos too (if allowed)

**Stop sharing:**
- Click shared item → Share → Manage Shared File → Remove Access

**Gotcha:** iCloud links require recipients to have Apple ID to edit (viewing works for anyone).

## Google Drive

**Share a file/folder:**
1. Right-click → Share
2. Add people by email (they get access directly)
3. OR click "Get link" → Change to "Anyone with link"
4. Set role: Viewer, Commenter, or Editor

**Link settings:**
- "Restricted" = only specific people
- "Anyone with link" = anyone who has the URL
- Set expiration date in advanced settings

**Stop sharing:**
- Right-click → Share → Remove people or turn off link

**Gotcha:** Files shared with you appear in "Shared with me", not "My Drive" unless you add them.

## Dropbox

**Share a file/folder:**
1. Right-click file → Share
2. Enter emails OR create a link
3. Choose "Can edit" or "Can view"

**Link settings:**
- Set password (paid plans)
- Set expiration (paid plans)
- Disable downloads (view only)

**Shared folder:**
- The folder appears in everyone's Dropbox
- Changes sync for everyone
- Leaving the folder removes it from your Dropbox (doesn't delete for others)

**Stop sharing:**
- Settings icon on shared link → Delete link

## OneDrive

**Share a file/folder:**
1. Right-click → Share
2. Choose "Anyone with the link" or "Specific people"
3. Set permissions and optional password/expiration

**Link options:**
- Allow editing on/off
- Block download
- Set expiration date

**Stop sharing:**
- Click "Manage access" → remove people or links

**Gotcha:** Work vs Personal OneDrive have different sharing rules. Work may be restricted by IT policy.

## Permission Levels Explained

| Level | What they can do |
|-------|-----------------|
| Viewer | See the file, download it |
| Commenter | View + leave comments (Google Docs) |
| Editor | View + modify + delete |
| Owner | Full control, can reshare, transfer ownership |

**Rule of thumb:** Give minimum needed. Start with Viewer, upgrade if needed.

## Security Tips

- **Set expiration on links** — one-time shares shouldn't live forever
- **Review sharing quarterly** — remove old access
- **Don't share entire drives** — share specific folders
- **Password-protect sensitive files** — when available
- **For truly sensitive docs** — send via secure message, not cloud link


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cloud",
  "displayName": "Cloud",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770918021294,
    "commit": "https://github.com/openclaw/skills/commit/4c691b1c67bdb068a64465719fdaf72e8962742e"
  },
  "history": []
}
```

