---
name: App Store
description: Publish and manage iOS and Android apps with account setup, submission workflows, review compliance, and rejection handling.
---

## Scope

App Store Connect (iOS) and Google Play Console (Android). Covers the full publishing lifecycle from account creation to updates. For keyword optimization, see `app-store-optimization` skill.

---

## Account Setup

| Platform | Cost | Time | Key Steps |
|----------|------|------|-----------|
| Apple Developer Program | $99/year | 1-7 days | Enroll → D-U-N-S (orgs) → Payment → Agreements |
| Google Play Console | $25 once | Minutes-48h | Register → Identity verification → Payment profile |

**Apple gotchas:**
- D-U-N-S number required for organizations (free, takes 1-2 weeks)
- Legal entity name must match D-U-N-S exactly
- Agreements (Paid Apps, Apple Pay) must be accepted before features work

**Google gotchas:**
- Identity verification can take 48h+ for new accounts
- Closed testing track required before production (20+ testers, 14+ days for new apps since 2023)

---

## iOS Signing (The Hard Part)

| Asset | What It Is | Where Created | Expires |
|-------|------------|---------------|---------|
| Distribution Certificate | Your signing identity | Keychain → App Store Connect | 1 year |
| Provisioning Profile | Links cert + app ID + devices | App Store Connect | 1 year |
| App ID | Unique identifier (bundle ID) | App Store Connect | Never |

**When Xcode says "No signing identity":**
1. Check certificate exists in Keychain Access (login keychain)
2. Check provisioning profile includes that certificate
3. Check bundle ID in Xcode matches App ID exactly
4. Revoke and recreate if nothing else works

**Automatic vs Manual Signing:**
- Automatic: Xcode manages everything (fine for solo devs)
- Manual: Required for CI/CD, teams, or multiple apps
- Never mix — pick one approach per project

---

## Submission Checklist

Pre-submit verification (both platforms):

- [ ] Privacy policy URL live and accessible
- [ ] All required permissions have usage descriptions
- [ ] App works without network (or handles offline gracefully)
- [ ] No placeholder content, "lorem ipsum", or test data
- [ ] Screenshots match actual app UI (no misleading marketing)
- [ ] Contact support email valid and monitored

**iOS-specific:**
- [ ] Export Compliance (ITSAppUsesNonExemptEncryption in Info.plist)
- [ ] App Tracking Transparency if using IDFA
- [ ] Privacy manifest (PrivacyInfo.xcprivacy) for required APIs

**Android-specific:**
- [ ] Target SDK meets current requirement (currently API 34)
- [ ] Data safety form completed
- [ ] Content rating questionnaire filled
- [ ] 20+ testers on closed track for 14+ days (new apps)

---

## Common Rejections

| Code | Meaning | Fix |
|------|---------|-----|
| **4.2** (iOS) | Minimum functionality | Add features, or argue value proposition in appeal |
| **4.3** (iOS) | Spam/duplicate | Differentiate significantly from your other apps |
| **5.1.1** (iOS) | Data collection | Implement App Tracking Transparency, update privacy manifest |
| **2.1** (iOS) | Crashes/bugs | Test on real devices, check Crashlytics |
| Deceptive behavior (Android) | Misleading metadata | Match screenshots to real functionality |
| Broken functionality (Android) | App doesn't work as described | Full QA on production build |

**Appeal strategy:**
1. Read rejection reason carefully (don't assume)
2. If misunderstanding: Explain with screenshots, video if needed
3. If valid: Fix issue, note what changed in resolution notes
4. Never resubmit identical binary hoping for different reviewer

---

## Review Timeline

| Platform | Typical | Expedited | Slower Periods |
|----------|---------|-----------|----------------|
| Apple | 24-48h | Request via App Review form | New iOS launches, holidays |
| Google | 2-6h | N/A | Initial submissions, policy violations |

**Apple expedited review:** Only for critical bugs, time-sensitive events. Overuse = ignored.

---

## Monetization Setup

**In-app purchases (IAP):**
1. Create products in App Store Connect / Play Console
2. Implement StoreKit (iOS) / BillingClient (Android)
3. Set up server-side receipt validation (don't trust client)
4. Handle sandbox vs production environments

**Subscriptions:**
- Configure introductory offers, free trials, grace periods
- Implement subscription lifecycle: renewal, cancellation, billing retry
- Server notifications endpoint for real-time status updates
- Test with sandbox accounts (both platforms have quirks)

**Revenue splits:** Apple/Google take 15-30% (15% for Small Business Program or after year 1 of subscription).

---

## Multi-App Management

**Organization structure:**
- Apple: One enrollment, multiple apps, team roles per app
- Google: One developer account, multiple apps, user permissions

**Team roles (critical):**
- Separate "submit builds" from "release to production"
- Marketing should access metadata only
- Finance sees revenue, not code

**Cross-platform releases:**
- Submit iOS first (longer review)
- Hold Android release until iOS approved
- Use phased rollout to catch issues early

---

## When to Load More

| Situation | Reference |
|-----------|-----------|
| Keyword optimization, A/B testing | `app-store-optimization` skill |
| Generating release notes from git | `app-store-changelog` skill |
| TestFlight/internal testing setup | `testing.md` |
| CI/CD automation (fastlane, APIs) | `automation.md` |

## [Additional Markdown]

### automation.md

# CI/CD & Automation

## Fastlane (Recommended)

### Why fastlane
- Single tool for both iOS and Android
- Handles screenshots, certificates, builds, uploads
- Active community, well-documented

### Key lanes

**iOS:**
```ruby
lane :beta do
  increment_build_number
  build_app(scheme: "MyApp")
  upload_to_testflight
end

lane :release do
  build_app(scheme: "MyApp")
  upload_to_app_store(
    submit_for_review: true,
    automatic_release: true
  )
end
```

**Android:**
```ruby
lane :beta do
  gradle(task: "bundleRelease")
  upload_to_play_store(track: "internal")
end

lane :release do
  gradle(task: "bundleRelease")
  upload_to_play_store(track: "production")
end
```

### Match (iOS signing)
- Stores certificates/profiles in git repo or cloud storage
- All team members use same signing identity
- `fastlane match appstore` to sync production certs
- `fastlane match adhoc` for TestFlight/internal builds

---

## App Store Connect API

### Setup
1. Create API key in App Store Connect (Users → Keys)
2. Download .p8 file (only downloadable once)
3. Note Issuer ID and Key ID

### Authentication
```bash
# Generate JWT (required for all requests)
JWT=$(generate_jwt --issuer $ISSUER_ID --key-id $KEY_ID --private-key key.p8)
curl -H "Authorization: Bearer $JWT" https://api.appstoreconnect.apple.com/v1/apps
```

### Common operations
- List apps: `GET /v1/apps`
- Get build status: `GET /v1/builds`
- Create version: `POST /v1/appStoreVersions`
- Submit for review: `POST /v1/appStoreVersionSubmissions`

### Rate limits
- 3600 requests per hour per key
- Use pagination, don't poll excessively

---

## Google Play Developer API

### Setup
1. Create service account in Google Cloud Console
2. Grant access in Play Console (Settings → API access)
3. Download JSON credentials

### Authentication
```python
from google.oauth2 import service_account
credentials = service_account.Credentials.from_service_account_file(
    'service-account.json',
    scopes=['https://www.googleapis.com/auth/androidpublisher']
)
```

### Common operations
- Upload APK/AAB: `edits.bundles.upload`
- Update track: `edits.tracks.update`
- Get review status: `reviews.list`

### Workflow
1. Create edit: `edits.insert`
2. Upload bundle
3. Assign to track
4. Commit edit: `edits.commit`
5. (Edit = transaction, commit = publish)

---

## CI/CD Pipeline Tips

### Secrets management
- Never commit certificates, .p8 files, or JSON credentials
- Use CI secrets (GitHub Secrets, GitLab Variables)
- Match stores certs in encrypted git repo

### Build numbers
- iOS: Increment automatically per CI run
- Android: Use versionCode = CI build number or timestamp
- Both: Never reuse build numbers

### Caching
- Cache Pods/node_modules/Gradle dependencies
- iOS: Cache derived data for faster builds
- Android: Cache `.gradle` directory

### Typical workflow
```yaml
# Pseudo-workflow
on: push to main
jobs:
  build:
    - Checkout
    - Setup Ruby/Node/Java
    - Install dependencies
    - Run tests
    - Build release
    - Upload to TestFlight/Internal track
  
  release: # manual trigger
    - Download artifacts
    - Upload to App Store/Production
    - Tag release in git
```

### testing.md

# Testing & Beta Distribution

## TestFlight (iOS)

### Setup
1. Upload build via Xcode or Transporter
2. Wait for processing (10-30 min)
3. Add to Internal Testing group (automatic, no review)
4. Add to External Testing group (requires App Review ~24h first time)

### Groups
- **Internal testers:** Up to 100, App Store Connect users only
- **External testers:** Up to 10,000, anyone with email invite
- **Public link:** Unlimited, but counts toward 10k

### Build expiration
- Builds expire after 90 days
- Users get warning notifications
- New build = new review (if external)

### Common issues
- "Build processing" stuck: Wait, or contact Apple Developer Support
- "Missing compliance": Add export compliance key to Info.plist
- Testers not receiving invite: Check spam, verify email, resend

---

## Google Play Internal/Closed Testing

### Tracks (in order of openness)
1. **Internal testing:** Up to 100 testers, no review, instant
2. **Closed testing:** Invite by email or Google Group, reviewed
3. **Open testing:** Anyone can opt-in, reviewed, public
4. **Production:** Full release

### New app requirement (2023+)
Before production, new apps must:
- Have 20+ testers on closed track
- Run for 14+ days
- Testers must opt-in and use the app

### Managing testers
- Internal: Add emails directly in Console
- Closed: Create email list or use Google Group
- Share opt-in link (testers must have Google account)

### Common issues
- "Pending publication" forever: Ensure closed testing track is active
- Testers can't find app: They must opt-in via link first
- APK vs AAB: Always use AAB (Android App Bundle) for testing and production

---

## Testing Best Practices

### Device coverage
- iOS: Test on oldest supported iOS version + latest
- Android: Test on API levels you support (minSdkVersion to current)
- Real devices > simulators for store submissions

### Pre-submission QA
- Fresh install flow (not just upgrades)
- Offline behavior
- Permission denial handling
- Deep links work
- Push notifications arrive
- In-app purchases complete (sandbox)

### Crash monitoring
- Integrate Firebase Crashlytics or equivalent before launch
- Check crash-free rate in Console dashboards
- Apple requires > 99.5% crash-free for "good" status


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "app-store",
  "displayName": "App Store",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770927127634,
    "commit": "https://github.com/openclaw/skills/commit/eb178d3587c468a9c42974d9d74dba992db56032"
  },
  "history": []
}
```

