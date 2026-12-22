---
name: "CI-CD"
description: "Automate builds, tests, and deployments across web, mobile, and backend applications."
---

## When to Use

Trigger on: automated deployment, continuous integration, pipeline setup, GitHub Actions, GitLab CI, build failing, deploy automatically, CI configuration, release automation.

## Platform Selection

| Stack | Recommended | Why |
|-------|-------------|-----|
| Web (Next.js, Nuxt, static) | Vercel, Netlify | Zero-config, auto-deploys, preview URLs |
| Mobile (iOS/Android/Flutter) | Codemagic, Bitrise + Fastlane | Pre-configured signing, app store upload |
| Backend/Docker | GitHub Actions, GitLab CI | Full control, self-hosted runners option |
| Monorepo | Nx/Turborepo + GHA | Affected detection, build caching |

**Decision tree:** If platform handles deploy automatically (Vercel, Netlify) → skip custom CI. Only add GitHub Actions when you need tests, custom builds, or deploy to your own infra.

## Quick Start Templates

For copy-paste workflows, see `templates.md`.

## Common Pipeline Pitfalls

| Mistake | Impact | Fix |
|---------|--------|-----|
| Using `latest` image tags | Builds break randomly | Pin versions: `node:20.11.0` |
| Not caching dependencies | +5-10 min per build | Cache `node_modules`, `.next/cache` |
| Secrets in workflow files | Leaked in logs/PRs | Use platform secrets, OIDC for cloud |
| Missing `timeout-minutes` | Stuck jobs burn budget | Always set: `timeout-minutes: 15` |
| No `concurrency` control | Redundant runs on rapid pushes | Group by branch/PR |
| Building on every push | Wasted resources | Build on push to main, test on PRs |

## Mobile-Specific: Code Signing

The #1 pain point. iOS requires certificates + provisioning profiles. Android requires keystores.

**The fix:** Use **Fastlane Match** — stores certs/profiles in git repo, syncs across team and CI.

```bash
# One-time setup
fastlane match init
fastlane match appstore

# In CI
fastlane match appstore --readonly
```

For detailed mobile CI/CD patterns (iOS, Android, Flutter), see `mobile.md`.

## Web-Specific: Build Caching

Next.js/Nuxt builds are slow without cache. The `No Cache Detected` warning = full rebuild.

```yaml
# GitHub Actions: persist Next.js cache
- uses: actions/cache@v4
  with:
    path: .next/cache
    key: nextjs-${{ hashFiles('**/package-lock.json') }}
```

For framework-specific configs, see `web.md`.

## Debugging Failed Builds

| Error Pattern | Likely Cause | Check |
|---------------|--------------|-------|
| Works locally, fails in CI | Environment drift | Node version, env vars, OS |
| Intermittent failures | Flaky tests, resource limits | Retry logic, increase timeout |
| `ENOENT` / file not found | Build order, missing artifact | Check `needs:` dependencies |
| Exit code 137 | Out of memory | Use larger runner or optimize |
| Certificate/signing errors | Expired or mismatched creds | Regenerate with Match/Fastlane |

## What This Doesn't Cover

- Container orchestration (Kubernetes) → see `k8s` skill
- Server configuration → see `server` skill
- Monitoring and observability → see `monitoring` skill

## [Additional Markdown]

### mobile.md

# Mobile CI/CD Patterns

## iOS Code Signing with Fastlane Match

**The problem:** Certificates expire, provisioning profiles need device UDIDs, teams share creds insecurely.

**The solution:** Fastlane Match stores everything in an encrypted git repo.

### Setup (one time)

```bash
# Install Fastlane
gem install fastlane

# Initialize Match
fastlane match init
# Choose: git repo for storage
# Creates Matchfile

# Generate certificates (development + appstore)
fastlane match development
fastlane match appstore
```

### In CI (GitHub Actions)

```yaml
jobs:
  build-ios:
    runs-on: macos-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      - uses: ruby/setup-ruby@v1
        with:
          bundler-cache: true
      - name: Install certificates
        run: fastlane match appstore --readonly
        env:
          MATCH_PASSWORD: ${{ secrets.MATCH_PASSWORD }}
          MATCH_GIT_BASIC_AUTHORIZATION: ${{ secrets.MATCH_GIT_AUTH }}
      - name: Build and upload
        run: fastlane ios release
```

### Common iOS Errors

| Error | Fix |
|-------|-----|
| `No signing certificate` | Run `fastlane match appstore` |
| `Profile doesn't include certificate` | Regenerate: `match --force` |
| `ITMS-90035: Invalid signature` | Wrong provisioning profile type |
| `Apple ID disabled` | Wait 24h or use App Store Connect API key |

## Android Signing

```yaml
jobs:
  build-android:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: 17
      - name: Decode keystore
        run: echo "${{ secrets.KEYSTORE_BASE64 }}" | base64 -d > android/app/release.keystore
      - name: Build APK
        run: |
          cd android
          ./gradlew assembleRelease
        env:
          KEYSTORE_PASSWORD: ${{ secrets.KEYSTORE_PASSWORD }}
          KEY_ALIAS: ${{ secrets.KEY_ALIAS }}
          KEY_PASSWORD: ${{ secrets.KEY_PASSWORD }}
```

**Critical:** Never lose your upload keystore. Google Play doesn't allow key changes.

## Flutter

```yaml
jobs:
  build-flutter:
    runs-on: macos-latest
    timeout-minutes: 45
    steps:
      - uses: actions/checkout@v4
      - uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.24'
          cache: true
      - run: flutter pub get
      - run: flutter test
      - run: flutter build ios --release --no-codesign
      - run: flutter build appbundle --release
```

## Platform Comparison

| Platform | Best For | macOS Runners | Free Tier |
|----------|----------|---------------|-----------|
| **Codemagic** | Flutter | Included | 500 min/month |
| **Bitrise** | Enterprise | Included | 200 builds/month |
| **GitHub Actions** | Existing GH users | $0.08/min | 2000 min Linux only |
| **Xcode Cloud** | Apple-only shops | Included | 25 hrs/month |

## Speeding Up Mobile Builds

1. **Cache CocoaPods:** `~/.cocoapods` and `Pods/`
2. **Cache Gradle:** `~/.gradle/caches`
3. **Skip code signing in test jobs:** `--no-codesign`
4. **Use M1/M2 runners when available:** 2-3x faster than Intel

### templates.md

# CI/CD Templates

Copy-paste workflows for common stacks.

## Node.js / Next.js (GitHub Actions)

```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: npm
      - run: npm ci
      - run: npm test
      - run: npm run build

  deploy:
    needs: test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      # Add your deploy step here
```

## Python / FastAPI

```yaml
name: CI
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
          cache: pip
      - run: pip install -r requirements.txt
      - run: pytest
```

## Docker Build & Push

```yaml
name: Docker
on:
  push:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: docker/setup-buildx-action@v3
      - uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - uses: docker/build-push-action@v5
        with:
          push: true
          tags: ghcr.io/${{ github.repository }}:${{ github.sha }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

## GitLab CI (Basic)

```yaml
stages:
  - test
  - build
  - deploy

test:
  stage: test
  image: node:20
  script:
    - npm ci
    - npm test
  cache:
    key: $CI_COMMIT_REF_SLUG
    paths:
      - node_modules/

build:
  stage: build
  image: node:20
  script:
    - npm ci
    - npm run build
  artifacts:
    paths:
      - dist/

deploy:
  stage: deploy
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
  script:
    - echo "Deploy to production"
```

## Concurrency Control

Prevent redundant builds on rapid pushes:

```yaml
# GitHub Actions
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

```yaml
# GitLab CI
workflow:
  auto_cancel:
    on_new_commit: interruptible
```

### web.md

# Web CI/CD Patterns

## Build Caching

### Next.js

The `.next/cache` directory must persist between builds.

```yaml
# GitHub Actions
- uses: actions/cache@v4
  with:
    path: |
      .next/cache
    key: nextjs-${{ runner.os }}-${{ hashFiles('**/package-lock.json') }}-${{ hashFiles('**/*.js', '**/*.ts', '**/*.tsx') }}
    restore-keys: |
      nextjs-${{ runner.os }}-${{ hashFiles('**/package-lock.json') }}-
      nextjs-${{ runner.os }}-
```

Without this: `No Cache Detected` → full rebuild every time.

### Nuxt

```yaml
- uses: actions/cache@v4
  with:
    path: |
      .nuxt
      .output
      node_modules/.cache
    key: nuxt-${{ hashFiles('**/package-lock.json') }}
```

### Turborepo (Monorepo)

```yaml
- uses: actions/cache@v4
  with:
    path: .turbo
    key: turbo-${{ github.sha }}
    restore-keys: turbo-
```

## Preview Deploys

Most platforms do this automatically:
- **Vercel:** Every PR gets `https://<project>-<hash>.vercel.app`
- **Netlify:** Every PR gets `https://deploy-preview-<n>--<project>.netlify.app`

### Self-hosted preview deploys

Use branch-based subdomains:

```yaml
deploy-preview:
  if: github.event_name == 'pull_request'
  runs-on: ubuntu-latest
  steps:
    - name: Deploy to preview
      run: |
        BRANCH_SLUG=$(echo "${{ github.head_ref }}" | sed 's/[^a-z0-9]/-/g')
        # Deploy to https://${BRANCH_SLUG}.preview.yoursite.com
```

## Environment Variables

| Platform | Where to Set | Secret Support |
|----------|--------------|----------------|
| Vercel | Project Settings → Environment Variables | Yes (encrypted) |
| Netlify | Site Settings → Build & Deploy → Environment | Yes |
| GitHub Actions | Repo Settings → Secrets | Yes |
| GitLab CI | Settings → CI/CD → Variables | Yes (masked) |

**Pattern:** Use different vars per environment:
- `NEXT_PUBLIC_API_URL` → changes per deploy target
- `DATABASE_URL` → different for preview/staging/prod

**Gotcha:** `NEXT_PUBLIC_*` vars are baked into the build. Changing them requires a redeploy.

## Framework-Specific Considerations

| Framework | Self-Host Complexity | Notes |
|-----------|---------------------|-------|
| Next.js | Medium | ISR requires specific infra. App Router needs Node 18+. |
| Nuxt 3 | Low | Nitro compiles to any target. Most portable. |
| SvelteKit | Low | Adapter system. Smallest bundles. |
| Astro | Very Low | Static by default. SSR optional. |
| Remix | Low | Explicit about what runs where. No platform magic. |

## Deploying to VPS

```yaml
deploy:
  runs-on: ubuntu-latest
  steps:
    - uses: actions/checkout@v4
    - run: npm ci && npm run build
    - name: Deploy via SSH
      uses: appleboy/scp-action@v0.1.7
      with:
        host: ${{ secrets.SSH_HOST }}
        username: ${{ secrets.SSH_USER }}
        key: ${{ secrets.SSH_KEY }}
        source: "dist/*"
        target: "/var/www/app"
    - name: Restart service
      uses: appleboy/ssh-action@v1.0.3
      with:
        host: ${{ secrets.SSH_HOST }}
        username: ${{ secrets.SSH_USER }}
        key: ${{ secrets.SSH_KEY }}
        script: sudo systemctl restart myapp
```

## Common Issues

| Problem | Solution |
|---------|----------|
| Build works locally, fails in CI | Check Node version, env vars, OS differences |
| `NEXT_PUBLIC_*` undefined | Variable not set in build environment |
| Preview deploys cost too much | Limit to specific branches, auto-delete after merge |
| Bundle size creeping up | Add size-limit check to CI |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "ci-cd",
  "displayName": "CI-CD",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770914314723,
    "commit": "https://github.com/openclaw/skills/commit/be0083814ba0282f9771f23eebac6b2284781a51"
  },
  "history": []
}
```

