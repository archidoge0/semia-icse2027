---
name: Twitter Command Center (Search + Monitor)
description: "Search X (Twitter) in real time, monitor trends, extract posts, and analyze social media data—perfect for social listening and intelligence gathering. Safe read-only operations by default."
homepage: https://openclaw.ai
metadata: {"openclaw":{"emoji":"🐦","requires":{"bins":["curl","python3"],"env":["AISA_API_KEY"]},"primaryEnv":"AISA_API_KEY"}}
---

# OpenClaw Twitter 🐦

**Twitter/X data access and automation for autonomous agents. Powered by AIsa.**

One API key. Full Twitter intelligence.

---

## ⚠️ IMPORTANT SECURITY NOTICE

This skill provides two types of operations:

### ✅ Read Operations (SAFE - Recommended for Most Users)
- User profiles, tweets, search, trends, followers
- **No authentication required**
- **No credentials transmitted**
- **Safe for production use**

### ⚠️ Write Operations (HIGH RISK - Use Only with Dedicated Accounts)
- Posting, liking, retweeting
- **Requires transmitting email + password + proxy to third-party API**
- **Security Risk**: Full account access granted to `api.aisa.one`

**⚠️ CRITICAL**: Never use write operations with your primary Twitter account. Create dedicated automation accounts only.

---

## 🔥 What Can You Do? (Safe Read Operations)

### Monitor Influencers
```
"Get Elon Musk's latest tweets and notify me of any AI-related posts"
```

### Track Trends
```
"What's trending on Twitter worldwide right now?"
```

### Social Listening
```
"Search for tweets mentioning our product and analyze sentiment"
```

### Competitor Intelligence
```
"Monitor @anthropic and @GoogleAI - alert me on new announcements"
```

### User Research
```
"Find AI researchers in the Bay Area and show their recent work"
```

---

## Quick Start

```bash
export AISA_API_KEY="your-key"
```

Get your API key at [aisa.one](https://aisa.one)

---

## Core Capabilities

### ✅ Read Operations (No Login Required - Safe)

All read operations are safe and require only your AIsa API key. No Twitter credentials needed.

#### Get User Information

```bash
curl "https://api.aisa.one/apis/v1/twitter/user/info?userName=elonmusk" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

#### Get User's Latest Tweets

```bash
curl "https://api.aisa.one/apis/v1/twitter/user/user_last_tweet?userName=elonmusk" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

#### Search Tweets (Advanced)

**Important**: `queryType` parameter is required (Latest or Top)

```bash
# Search latest tweets
curl "https://api.aisa.one/apis/v1/twitter/tweet/advanced_search?query=AI+agents&queryType=Latest" \
  -H "Authorization: Bearer $AISA_API_KEY"

# Search top tweets
curl "https://api.aisa.one/apis/v1/twitter/tweet/advanced_search?query=AI+agents&queryType=Top" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

#### Get Trending Topics

```bash
# Worldwide trends (woeid=1)
curl "https://api.aisa.one/apis/v1/twitter/trends?woeid=1" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

#### Search Users

```bash
curl "https://api.aisa.one/apis/v1/twitter/user/search_user?keyword=AI+researcher" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

#### Get Tweet Details by ID

```bash
curl "https://api.aisa.one/apis/v1/twitter/tweet/tweetById?tweet_ids=123456789" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

#### Get User Followers

```bash
curl "https://api.aisa.one/apis/v1/twitter/user/user_followers?userName=elonmusk" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

#### Get User Followings

```bash
curl "https://api.aisa.one/apis/v1/twitter/user/user_followings?userName=elonmusk" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

---

## ⚠️ Write Operations (High Risk - Requires Authentication)

**🚨 CRITICAL SECURITY WARNING**

Write operations require you to:
1. Send your Twitter email, password, and proxy credentials to `api.aisa.one`
2. Trust a third-party service with full account access
3. Accept responsibility for account security

**NEVER use these operations with:**
- ❌ Your primary Twitter account
- ❌ Accounts with sensitive data
- ❌ Verified or high-value accounts
- ❌ Accounts you cannot afford to lose

**ONLY use with:**
- ✅ Dedicated test/automation accounts
- ✅ Unique passwords not used elsewhere
- ✅ Accounts created specifically for this purpose
- ✅ After reviewing AIsa's security policies

**You acknowledge and accept all risks by using write operations.**

---

### Write Operations API Reference

> ⚠️ **Warning**: All write operations require prior authentication via login endpoint.

#### Step 1: Account Login (Async Operation)

```bash
curl -X POST "https://api.aisa.one/apis/v1/twitter/user_login_v3" \
  -H "Authorization: Bearer $AISA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "user_name": "test_automation_account",
    "email": "test@example.com",
    "password": "unique_password_here",
    "proxy": "http://user:pass@proxy-ip:port"
  }'
```

**Login is asynchronous** - check status after submission.

#### Step 2: Check Login Status

```bash
curl "https://api.aisa.one/apis/v1/twitter/get_my_x_account_detail_v3?user_name=test_automation_account" \
  -H "Authorization: Bearer $AISA_API_KEY"
```

#### Post a Tweet

```bash
curl -X POST "https://api.aisa.one/apis/v1/twitter/send_tweet_v3" \
  -H "Authorization: Bearer $AISA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "user_name": "test_automation_account",
    "text": "Hello from OpenClaw!"
  }'
```

#### Like a Tweet

```bash
curl -X POST "https://api.aisa.one/apis/v1/twitter/like_tweet_v3" \
  -H "Authorization: Bearer $AISA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "user_name": "test_automation_account",
    "tweet_id": "1234567890"
  }'
```

#### Retweet

```bash
curl -X POST "https://api.aisa.one/apis/v1/twitter/retweet_v3" \
  -H "Authorization: Bearer $AISA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "user_name": "test_automation_account",
    "tweet_id": "1234567890"
  }'
```

#### Update Profile

```bash
curl -X POST "https://api.aisa.one/apis/v1/twitter/update_profile_v3" \
  -H "Authorization: Bearer $AISA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "user_name": "test_automation_account",
    "name": "New Name",
    "bio": "New bio"
  }'
```

---

## Python Client

### Safe Read Operations

```bash
# User operations (safe)
python3 {baseDir}/scripts/twitter_client.py user-info --username elonmusk
python3 {baseDir}/scripts/twitter_client.py tweets --username elonmusk
python3 {baseDir}/scripts/twitter_client.py followers --username elonmusk
python3 {baseDir}/scripts/twitter_client.py followings --username elonmusk

# Search & Discovery (safe)
python3 {baseDir}/scripts/twitter_client.py search --query "AI agents"
python3 {baseDir}/scripts/twitter_client.py user-search --keyword "AI researcher"
python3 {baseDir}/scripts/twitter_client.py trends --woeid 1
```

### ⚠️ Write Operations (High Risk)

**Only use with dedicated test accounts:**

```bash
# Login (use test account only!)
python3 {baseDir}/scripts/twitter_client.py login \
  --username test_automation_account \
  --email test@example.com \
  --password unique_password \
  --proxy "http://user:pass@ip:port"

# Check account status
python3 {baseDir}/scripts/twitter_client.py account --username test_automation_account

# Post operations (after login)
python3 {baseDir}/scripts/twitter_client.py post \
  --username test_automation_account \
  --text "Test post"

python3 {baseDir}/scripts/twitter_client.py like \
  --username test_automation_account \
  --tweet-id 1234567890

python3 {baseDir}/scripts/twitter_client.py retweet \
  --username test_automation_account \
  --tweet-id 1234567890
```

---

## API Endpoints Reference

### Read Operations (Safe)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/twitter/user/info` | GET | Get user profile |
| `/twitter/user/user_last_tweet` | GET | Get user's recent tweets |
| `/twitter/user/user_followers` | GET | Get user followers |
| `/twitter/user/user_followings` | GET | Get user followings |
| `/twitter/user/search_user` | GET | Search users by keyword |
| `/twitter/tweet/advanced_search` | GET | Advanced tweet search |
| `/twitter/tweet/tweetById` | GET | Get tweets by IDs |
| `/twitter/trends` | GET | Get trending topics |

### Write Operations (⚠️ High Risk)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/twitter/user_login_v3` | POST | Login to account ⚠️ |
| `/twitter/send_tweet_v3` | POST | Send a tweet ⚠️ |
| `/twitter/like_tweet_v3` | POST | Like a tweet ⚠️ |
| `/twitter/retweet_v3` | POST | Retweet ⚠️ |

---

## Pricing

| Operation | Cost per Request |
|-----------|-----------------|
| Read operations | ~$0.0004 |
| Write operations | ~$0.001 |

Every API response includes `usage.cost` and `usage.credits_remaining` fields.

---

## Getting Started

### Step 1: Get API Key
Sign up at [aisa.one](https://aisa.one) and obtain your API key.

### Step 2: Add Credits
AIsa uses pay-as-you-go pricing. Add credits to your account.

### Step 3: Set Environment Variable
```bash
export AISA_API_KEY="your-key-here"
```

### Step 4: Start with Read Operations
Begin with safe read operations to familiarize yourself with the API.

**Only proceed to write operations if you have a specific need and dedicated test account.**

---

## Security Best Practices

1. **Default to read-only** - Most use cases don't need write access
2. **Separate accounts** - Never mix automation with personal accounts
3. **Unique credentials** - Use unique passwords for automation accounts
4. **Environment variables** - Never hardcode credentials in scripts
5. **Monitor activity** - Regularly check your AIsa dashboard
6. **Rotate keys** - Periodically rotate API keys
7. **Minimal permissions** - Only use write operations when absolutely necessary
8. **Test thoroughly** - Always test with test accounts first
9. **Review ToS** - Understand both Twitter and AIsa terms of service
10. **Have a backup plan** - Be prepared for account suspension

---

## Documentation

- [Full API Reference](https://aisa.mintlify.app/api-reference/introduction)
- [AIsa Security Policies](https://aisa.one)
- [OpenClaw Documentation](https://openclaw.ai)
- [ClawHub Package](https://www.clawhub.com/aisa-one/openclaw-twitter)

---

## Support

- API Issues: Contact AIsa support at [aisa.one](https://aisa.one)
- Skill Issues: Open issue on GitHub
- Security Concerns: Review AIsa security documentation

---

## Disclaimer

This skill facilitates access to Twitter data through AIsa's API. Write operations require transmitting credentials to a third-party service. Users assume all responsibility and risk. The authors and AIsa are not liable for account suspension, data loss, or security breaches. Use at your own risk.

## [Additional Markdown]

### BEFORE_AFTER_COMPARISON.md

# Before & After Comparison

## Visual Guide to Security Improvements

### 1. README.md Header

#### ❌ BEFORE
```markdown
# OpenClaw Twitter 🐦

Twitter/X data and automation for autonomous agents. Powered by AIsa.

## Installation

```bash
export AISA_API_KEY="your-key"
```
```

**Problem:** Jumps straight to installation with no security context

---

#### ✅ AFTER
```markdown
# OpenClaw Twitter 🐦

Twitter/X data and automation for autonomous agents. Powered by AIsa.

## ⚠️ Security Notice

This skill provides two types of operations with different security profiles:

### ✅ Read Operations (SAFE - Recommended)
- User info, tweets, search, trends, followers
- **No authentication required**
- **No credentials transmitted**
- Safe for production use

### ⚠️ Write Operations (HIGH RISK - Use with Extreme Caution)
- Posting tweets, liking, retweeting
- **Requires transmitting sensitive credentials to third-party API**
- Email, password, and proxy are sent to `api.aisa.one`

**⚠️ CRITICAL WARNING**: Write operations involve trusting a third-party 
service with full account access. While AIsa is a legitimate API provider, 
this represents significant security risk.

**Strong Recommendations if Using Write Operations:**
- ❌ **NEVER use your primary Twitter account**
- ✅ Create a dedicated automation/test account
- ✅ Use unique passwords not used elsewhere
- ✅ Enable 2FA on your main account
- ✅ Monitor account activity regularly
...
```

**Improvement:** Immediate, prominent security notice with clear risk classification

---

### 2. SKILL.md Title & Description

#### ❌ BEFORE
```markdown
name: Twitter Command Center (Search + Post)
description: "Search X (Twitter) in real time, extract relevant posts, 
and publish tweets/replies instantly—perfect for social listening, 
engagement, and rapid content ops."
```

**Problem:** Emphasizes risky "Post" functionality

---

#### ✅ AFTER
```markdown
name: Twitter Command Center (Search + Monitor)
description: "Search X (Twitter) in real time, monitor trends, extract 
posts, and analyze social media data—perfect for social listening and 
intelligence gathering. Safe read-only operations by default."
```

**Improvement:** Emphasizes safe "Monitor" functionality, mentions security

---

### 3. SKILL.md Content Structure

#### ❌ BEFORE
```markdown
## 🔥 What Can You Do?

### Monitor Influencers
### Track Trends
### Social Listening
### Automated Engagement  ⚠️ (dangerous!)
### Competitor Intel

## Quick Start
[Mixed read and write examples]

## Core Capabilities
[Read and write operations mixed together]
```

**Problem:** Risky operations mixed with safe operations

---

#### ✅ AFTER
```markdown
## ⚠️ IMPORTANT SECURITY NOTICE
[Detailed risk classification]

## 🔥 What Can You Do? (Safe Read Operations)

### Monitor Influencers
### Track Trends
### Social Listening
### Competitor Intelligence
[All safe examples]

## Quick Start
[Only safe examples]

## Core Capabilities

### ✅ Read Operations (No Login Required - Safe)
[All safe operations with examples]

---

## ⚠️ Write Operations (High Risk - Requires Authentication)

**🚨 CRITICAL SECURITY WARNING**
[Multiple warnings before any write operation examples]
```

**Improvement:** Clear separation, safe operations first, risky operations warned and isolated

---

### 4. Python Client Help Text

#### ❌ BEFORE
```python
parser = argparse.ArgumentParser(
    description="OpenClaw Twitter - Twitter/X data and automation"
)

# Commands
subparsers.add_parser("login", help="Login to Twitter account")
subparsers.add_parser("post", help="Send a tweet")
```

**Problem:** No indication of risk in help text

---

#### ✅ AFTER
```python
parser = argparse.ArgumentParser(
    description="OpenClaw Twitter - Twitter/X data and automation",
    epilog="""
Security Notice:
  READ operations (user-info, tweets, search, etc.) are SAFE
  WRITE operations (login, post, like, retweet) are HIGH RISK
  
  Never use write operations with your primary Twitter account!
    """
)

# Commands with risk indicators
subparsers.add_parser("user-info", help="Get user information (SAFE)")
subparsers.add_parser("login", help="Login to Twitter account (⚠️ HIGH RISK)")
subparsers.add_parser("post", help="Send a tweet (⚠️ HIGH RISK)")
```

**Improvement:** Risk indicators in every command, epilog warning

---

### 5. Python Client Runtime Behavior

#### ❌ BEFORE
```python
def login(self, username: str, email: str, password: str, ...):
    """Login to Twitter account."""
    data = {"user_name": username, "email": email, ...}
    return self._request("POST", "/twitter/user_login_v3", data=data)

# User runs:
$ python twitter_client.py login --username myaccount --password xxx
[Immediately sends credentials with no warning]
```

**Problem:** Silent credential transmission

---

#### ✅ AFTER
```python
def login(self, username: str, email: str, password: str, ...):
    """
    Login to Twitter account.
    
    ⚠️ HIGH RISK OPERATION ⚠️
    
    This operation transmits your Twitter credentials to api.aisa.one.
    
    SECURITY WARNINGS:
    - NEVER use this with your primary Twitter account
    - Use only with dedicated test/automation accounts
    ...
    """
    print("⚠️  WARNING: Transmitting credentials to third-party API", file=sys.stderr)
    print("⚠️  Ensure you are using a dedicated test account only!", file=sys.stderr)
    ...

def print_security_warning():
    """Print prominent security warning."""
    print("\n" + "="*70, file=sys.stderr)
    print("⚠️  SECURITY WARNING", file=sys.stderr)
    print("="*70, file=sys.stderr)
    print("You are about to use a HIGH RISK write operation.", file=sys.stderr)
    ...

# User runs:
$ python twitter_client.py login --username test --password xxx

======================================================================
⚠️  SECURITY WARNING
======================================================================
You are about to use a HIGH RISK write operation.

This will transmit your Twitter credentials to api.aisa.one.

NEVER use this with your primary Twitter account!
Only use with dedicated test/automation accounts.

You assume all responsibility and risk.
======================================================================

⚠️  WARNING: Transmitting credentials to third-party API
⚠️  Ensure you are using a dedicated test account only!
[Then proceeds with operation]
```

**Improvement:** Multiple runtime warnings, hard to miss

---

### 6. Documentation Additions

#### ❌ BEFORE
```
Files:
- README.md (basic)
- SKILL.md (basic)
- twitter_client.py
```

**Problem:** No dedicated security documentation

---

#### ✅ AFTER
```
Files:
- README.md (enhanced with security warnings)
- SKILL.md (restructured with security focus)
- twitter_client.py (runtime warnings added)
- SECURITY.md (NEW - comprehensive security guide)
- SECURITY_IMPROVEMENTS.md (NEW - change documentation)
- DEPLOYMENT_GUIDE.md (NEW - how to deploy changes)
```

**Improvement:** Complete security documentation suite

---

## Summary of Key Improvements

### 1. Multiple Warning Layers
- ✅ Documentation warnings (README, SKILL.md)
- ✅ Code warnings (docstrings, comments)
- ✅ Runtime warnings (stderr output)
- ✅ Help text warnings (--help output)

### 2. Clear Risk Classification
- ✅ Safe operations clearly marked
- ✅ Risky operations prominently warned
- ✅ Visual indicators (✅ vs ⚠️)
- ✅ Consistent terminology

### 3. User Education
- ✅ Explains WHY operations are risky
- ✅ Describes threat scenarios
- ✅ Provides mitigation strategies
- ✅ Includes security checklist

### 4. Operational Guidance
- ✅ When to use read vs write
- ✅ How to use write operations safely
- ✅ What to do if things go wrong
- ✅ Monitoring and incident response

### 5. Legal Protection
- ✅ Clear disclosure of risks
- ✅ Explicit warnings at multiple points
- ✅ User acknowledgment of risk
- ✅ Disclaimer of liability

---

## User Experience Flow

### Safe User Journey (Recommended)
```
User wants to monitor Twitter
  ↓
Reads README → Sees "Read operations are SAFE"
  ↓
Uses search/trends/user-info commands
  ↓
No scary warnings, works great
  ↓
Happy user ✅
```

### Risky User Journey (Discouraged but Supported)
```
User wants to post tweets
  ↓
Reads README → Sees multiple security warnings
  ↓
Reads SKILL.md → More warnings + risk classification
  ↓
Reads SECURITY.md → Full threat model
  ↓
Decides to proceed with test account
  ↓
Runs login command → Runtime warning appears
  ↓
"This will transmit credentials. Are you sure?"
  ↓
User confirms → Uses dedicated test account
  ↓
Informed user, minimal risk ⚠️
```

---

## Addressing VirusTotal Concerns

### Concern 1: "Explicit handling of sensitive credentials"

**Our Response:**
```
✅ We now explicitly WARN users about this
✅ We explain the risks in detail
✅ We provide safer alternatives
✅ We require informed consent
```

### Concern 2: "Transmitting to third-party service"

**Our Response:**
```
✅ We disclose this transparently
✅ We explain the trust model
✅ We warn against using valuable accounts
✅ We provide security checklist
```

### Concern 3: "Significant security risk"

**Our Response:**
```
✅ We agree and say so prominently
✅ We classify operations by risk level
✅ We provide mitigation strategies
✅ We include incident response procedures
✅ We offer safer alternatives
```

---

## The Bottom Line

### What Changed
The **functionality** is the same - credentials are still transmitted to a third-party API for write operations.

### What Improved
The **disclosure, education, and guidance** are dramatically better:

- Users can't miss the warnings
- Users understand the risks
- Users know how to minimize harm
- Users can make informed decisions
- Safe alternatives are promoted

### Philosophy
We believe in **transparency over obscurity**. Rather than hide risky features, we:
1. Disclose risks honestly
2. Educate users thoroughly
3. Provide safer alternatives
4. Support informed decision-making

**Result:** Responsible security disclosure that protects both users and the project.

### DEPLOYMENT_GUIDE.md

# Deployment Guide - Security Improvements

## Quick Reference

This package contains security-enhanced versions of the OpenClaw Twitter skill files.

## Files Included

1. **README.md** - Enhanced user-facing documentation
2. **SKILL.md** - Restructured skill documentation with security warnings
3. **twitter_client.py** - Python client with runtime security warnings
4. **SECURITY.md** - Comprehensive security guide (NEW)
5. **SECURITY_IMPROVEMENTS.md** - Summary of changes made

## What Changed?

### Before: Original Files
- Casual presentation of high-risk operations
- Minimal security warnings
- Write operations presented as normal features

### After: Improved Files
- ⚠️ Prominent security warnings throughout
- Clear distinction between safe (read) and risky (write) operations
- Runtime warnings before credential transmission
- Comprehensive security documentation
- Risk mitigation guidance

## Deployment Steps

### Step 1: Backup Original Files

```bash
# Create backup directory
mkdir -p backups/$(date +%Y%m%d)

# Backup originals
cp README.md backups/$(date +%Y%m%d)/
cp SKILL.md backups/$(date +%Y%m%d)/
cp scripts/twitter_client.py backups/$(date +%Y%m%d)/
```

### Step 2: Deploy Improved Files

```bash
# Replace main documentation
cp README.md .
cp SKILL.md .

# Replace Python client
cp twitter_client.py scripts/

# Add new security documentation
cp SECURITY.md .
```

### Step 3: Update Package Metadata

Update your package version to reflect security improvements:

```json
{
  "name": "openclaw-twitter",
  "version": "1.1.0",  // Bump version
  "description": "Twitter/X data and automation with enhanced security warnings"
}
```

### Step 4: Update Distribution Files

If you have a `package.json`, `setup.py`, or similar:

```python
# setup.py example
setup(
    name="openclaw-twitter",
    version="1.1.0",
    # ...
    data_files=[
        ('', ['README.md', 'SKILL.md', 'SECURITY.md']),
    ],
)
```

### Step 5: Update ClawHub Listing

If your skill is listed on ClawHub or similar platforms:

1. Update description to mention "Enhanced Security"
2. Add link to SECURITY.md in the listing
3. Update screenshots to show security warnings
4. Add security badge if platform supports it

### Step 6: Notify Users

Create an announcement:

```markdown
## Security Update - Version 1.1.0

We've significantly enhanced the security documentation and warnings 
for OpenClaw Twitter:

✅ Prominent security warnings throughout documentation
✅ Clear risk classification (Safe vs High Risk operations)  
✅ Runtime warnings before credential transmission
✅ New comprehensive SECURITY.md guide
✅ Best practices and incident response procedures

**Action Required:**
- Review SECURITY.md before using write operations
- Update to latest version
- Verify you're using dedicated test accounts only

Read more: [SECURITY_IMPROVEMENTS.md](SECURITY_IMPROVEMENTS.md)
```

## Testing Checklist

Before deploying, verify:

- [ ] All improved files are in place
- [ ] SECURITY.md is accessible
- [ ] Python client shows warnings on write operations
- [ ] Documentation links work
- [ ] Version numbers are updated
- [ ] Backup of original files exists

## Testing the Improvements

### Test 1: Documentation Review

```bash
# Verify security warnings are prominent
head -50 README.md | grep -i "security\|warning\|risk"
head -50 SKILL.md | grep -i "security\|warning\|risk"
```

Should see multiple security-related lines in first 50 lines.

### Test 2: Runtime Warnings

```bash
# Test that write operations show warnings
export AISA_API_KEY="test-key"
python scripts/twitter_client.py login --help

# Should see "⚠️ HIGH RISK" in the help text
```

### Test 3: Safe Operations Work

```bash
# Verify read operations still work normally
python scripts/twitter_client.py user-info --username twitter

# Should work without any scary warnings (just normal operation)
```

## Rollback Plan

If issues occur:

```bash
# Restore from backup
cp backups/$(ls -t backups/ | head -1)/README.md .
cp backups/$(ls -t backups/ | head -1)/SKILL.md .
cp backups/$(ls -t backups/ | head -1)/twitter_client.py scripts/
```

## Communication Plan

### Internal Team

1. Share SECURITY_IMPROVEMENTS.md with team
2. Review changes in team meeting
3. Update internal documentation
4. Train support team on new security guidance

### External Users

1. Publish changelog highlighting security improvements
2. Email existing users (if contact list available)
3. Post announcement in community channels
4. Update website/documentation
5. Create blog post about security enhancements

### Example Changelog Entry

```markdown
## [1.1.0] - 2024-XX-XX

### Added
- Comprehensive SECURITY.md documentation
- Runtime security warnings for high-risk operations
- Security checklist for write operations
- Incident response procedures
- Threat model documentation

### Changed
- Restructured documentation to prioritize safe read operations
- Enhanced security warnings throughout all files
- Updated terminology (Search + Post → Search + Monitor)
- Improved help text with risk classifications

### Security
- Multiple layers of security warnings before credential transmission
- Clear disclosure of third-party credential handling
- Guidance on using dedicated test accounts only
- Risk mitigation strategies documented
```

## Monitoring After Deployment

Track these metrics:

1. **User Feedback**
   - Are users reading the security warnings?
   - Do support tickets show better understanding?
   - Any reports of security incidents?

2. **Usage Patterns**
   - Ratio of read vs write operations
   - Are users following recommendations?
   - Any suspicious activity patterns?

3. **Documentation Engagement**
   - Is SECURITY.md being accessed?
   - What pages get the most views?
   - Where do users drop off?

## Success Criteria

The deployment is successful if:

✅ No increase in security incidents
✅ User feedback is positive about transparency
✅ Support tickets show security awareness
✅ More users using read-only operations
✅ Fewer reports of compromised primary accounts

## FAQs

### Q: Do I need to remove write operations entirely?

**A:** No. While risky, write operations have legitimate use cases. The goal is **informed consent** - users should understand the risks and take appropriate precautions.

### Q: Will this scare away users?

**A:** Some users may be deterred from risky operations - **this is the desired outcome**. Users who proceed will do so with proper knowledge and precautions. This protects both users and the skill's reputation.

### Q: What if users ignore the warnings?

**A:** We've done our duty by providing multiple layers of warnings. Users who ignore them accept the risks. This protects us legally and ethically.

### Q: Should I add more technical controls?

**A:** Consider adding:
- API rate limiting on write operations
- Required security quiz before first write operation
- Logging and monitoring of write operations
- Optional 2FA for write operations in your tool

### Q: What about regulatory compliance?

**A:** If your skill handles personal data or operates in regulated industries, consult with legal counsel. Our security improvements help with compliance but may not be sufficient for all contexts.

## Support Resources

- **Technical Issues:** Open GitHub issue
- **Security Concerns:** Review SECURITY.md
- **API Questions:** Contact AIsa support at aisa.one
- **Emergency:** Follow incident response procedures in SECURITY.md

## Version History

- **v1.1.0** - Security enhancements (current)
- **v1.0.x** - Original version with basic warnings

## License & Attribution

These improvements maintain the original license terms. Credit the OpenClaw and AIsa teams in derivative works.

## Contact

For questions about these security improvements:
- Review SECURITY_IMPROVEMENTS.md for detailed rationale
- Open GitHub issue for technical questions
- Contact AIsa team for API security questions

---

**Remember:** The goal is transparency and user education, not security theater. Users should make informed decisions about their risk tolerance.

### NON_TEXT_FILES_REMOVAL.md

# Non-Text File Removal & Package Hygiene

## Issue Addressed

**Original Problem:** Package may contain non-text files like `.DS_Store` (macOS system files) that:
- Add unnecessary bloat
- Leak file system information
- Cause confusion on other operating systems
- Indicate unprofessional package management

**Common Culprits:**
- `.DS_Store` (macOS folder metadata)
- `Thumbs.db` (Windows thumbnail cache)
- `Desktop.ini` (Windows folder customization)
- `__pycache__/` (Python cache directories)
- `*.pyc` (Python compiled files)
- `*.swp` (Vim swap files)

## Solution Implemented

We've added comprehensive package hygiene tools:

### 1. `.gitignore` File ✅
**Purpose:** Prevent system files from being committed to version control

**Includes patterns for:**
- macOS system files (`.DS_Store`, `._*`, `.Spotlight-V100`, etc.)
- Windows system files (`Thumbs.db`, `Desktop.ini`, etc.)
- Linux backup files (`*~`, `.directory`)
- **CRITICAL:** Secrets and credentials (`.env`, `*.key`, `*.pem`)
- Python artifacts (`__pycache__/`, `*.pyc`)
- IDE files (`.vscode/`, `.idea/`)
- Temporary files (`*.log`, `*.tmp`)

### 2. `cleanup.sh` Script ✅
**Purpose:** Automated cleanup before package distribution

**Features:**
- Removes all system files recursively
- Cleans Python cache and artifacts
- Removes temporary and backup files
- Counts removed items
- Checks for potential secrets (API keys, passwords)
- Provides package summary (size, file count)
- Safe to run multiple times

**Usage:**
```bash
# Run before creating releases
./cleanup.sh

# Output shows what was removed and verifies no secrets
```

### 3. `PACKAGE_HYGIENE.md` Guide ✅
**Purpose:** Comprehensive documentation on maintaining clean packages

**Covers:**
- Files to always exclude
- Cleaning commands and scripts
- Git configuration best practices
- Pre-distribution checklist
- Archive creation (clean methods)
- Verification procedures
- Common mistakes to avoid
- CI/CD integration examples

## Quick Commands Reference

### Remove .DS_Store Files
```bash
# Find all .DS_Store files
find . -name ".DS_Store"

# Remove all .DS_Store files
find . -name ".DS_Store" -type f -delete

# Verify they're gone
find . -name ".DS_Store"  # Should return nothing
```

### Clean Package (Full)
```bash
# Use the automated script
./cleanup.sh

# Or manually
find . -name ".DS_Store" -delete
find . -name "._*" -delete
find . -name "Thumbs.db" -delete
find . -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -name "*.pyc" -delete
```

### Verify Clean Package
```bash
# Check for system files
find . -name ".DS_Store" -o -name "._*" -o -name "Thumbs.db"

# Check package size
du -sh .

# List all files
find . -type f | sort

# Count files
find . -type f | wc -l
```

### Create Clean Distribution Archive

#### Method 1: Git Archive (Recommended)
```bash
# Uses .gitattributes and .gitignore automatically
git archive --format=zip --output=openclaw-twitter-v1.1.0.zip HEAD

# Or tarball
git archive --format=tar.gz --output=openclaw-twitter-v1.1.0.tar.gz HEAD
```

#### Method 2: Manual ZIP with Exclusions
```bash
zip -r openclaw-twitter-v1.1.0.zip . \
  -x "*.DS_Store" \
  -x "._*" \
  -x "__pycache__/*" \
  -x "*.pyc" \
  -x ".git/*" \
  -x ".env"
```

#### Method 3: Manual Tar with Exclusions
```bash
tar czf openclaw-twitter-v1.1.0.tar.gz \
  --exclude=".DS_Store" \
  --exclude="._*" \
  --exclude="__pycache__" \
  --exclude="*.pyc" \
  --exclude=".git" \
  --exclude=".env" \
  .
```

## Verification After Archive Creation

```bash
# Extract to temporary directory
mkdir temp-verify
unzip openclaw-twitter-v1.1.0.zip -d temp-verify

# Verify no .DS_Store
find temp-verify -name ".DS_Store"  # Should return nothing

# Verify no other system files
find temp-verify -name "._*"        # Should return nothing
find temp-verify -name "Thumbs.db"  # Should return nothing

# Check for secrets
grep -r "sk-[a-zA-Z0-9]" temp-verify  # Should return nothing

# Review contents
find temp-verify -type f

# Clean up
rm -rf temp-verify
```

## Best Practices Going Forward

### 1. Always Clean Before Distribution
```bash
# Add to your release workflow
./cleanup.sh
git archive HEAD -o package.zip
```

### 2. Use Global Git Ignore
```bash
# Set up once on your machine
cat > ~/.gitignore_global << EOF
.DS_Store
._*
Thumbs.db
*.swp
.vscode/
.idea/
EOF

git config --global core.excludesfile ~/.gitignore_global
```

### 3. Pre-Commit Hook (Optional)
```bash
# Create .git/hooks/pre-commit
cat > .git/hooks/pre-commit << 'EOF'
#!/bin/bash
if git diff --cached --name-only | grep -q "\.DS_Store$"; then
    echo "❌ Error: Attempting to commit .DS_Store"
    exit 1
fi
EOF

chmod +x .git/hooks/pre-commit
```

### 4. CI/CD Check (Recommended)
```yaml
# Add to GitHub Actions or similar
- name: Check for system files
  run: |
    if find . -name ".DS_Store" | grep .; then
      echo "❌ .DS_Store files found"
      exit 1
    fi
```

## File Size Guidelines

After cleaning, your package should be:

| Size Range | Assessment |
|------------|------------|
| < 100 KB | ✅ Excellent (minimal package) |
| 100-500 KB | ✅ Good (typical size) |
| 500 KB - 2 MB | ⚠️ Check for bloat |
| > 2 MB | ❌ Likely contains unwanted files |

**Check your size:**
```bash
du -sh .
```

**Find largest files:**
```bash
find . -type f -exec du -h {} + | sort -rh | head -20
```

## What's Included in Clean Package

### ✅ Should Include
- Source code (`*.py`)
- Documentation (`*.md`)
- Configuration files (`.gitignore`, setup files)
- Scripts (`cleanup.sh`, etc.)
- License files
- Examples (if relevant)

### ❌ Should NOT Include
- `.DS_Store` (macOS metadata)
- `Thumbs.db` (Windows cache)
- `__pycache__/` (Python cache)
- `*.pyc` (compiled Python)
- `.env` (environment variables)
- `.vscode/`, `.idea/` (IDE settings)
- `*.log` (log files)
- `*.tmp` (temporary files)
- Credentials or API keys

## Troubleshooting

### Q: I keep creating .DS_Store files
**A:** This is normal on macOS. Just run `cleanup.sh` before distribution.

### Q: How do I prevent .DS_Store in the future?
**A:** 
1. Use the provided `.gitignore`
2. Set up global gitignore
3. Run cleanup script before releases
4. Use `git archive` for distribution

### Q: Are .DS_Store files dangerous?
**A:** Not dangerous, but unprofessional and may leak directory structure info.

### Q: What if I already distributed a package with .DS_Store?
**A:** 
1. Clean it now with `cleanup.sh`
2. Create new release with cleaned version
3. Notify users to update

### Q: How do I check if my package is clean?
**A:**
```bash
# Run these checks
find . -name ".DS_Store"  # Should be empty
find . -name "*.pyc"      # Should be empty
grep -r "sk-" .           # Should be empty
du -sh .                  # Should be reasonable size
```

## Integration with Security Improvements

The package hygiene improvements complement the security enhancements:

| Aspect | Security | Hygiene |
|--------|----------|---------|
| **Credentials** | ✅ Warnings | ✅ Excluded from git |
| **System Files** | — | ✅ Removed |
| **Professional** | ✅ Clear docs | ✅ Clean package |
| **Trust** | ✅ Transparent | ✅ Professional |

**Result:** A package that is both secure AND professional.

## Summary

### What We Added
1. ✅ `.gitignore` - Prevents system files from being committed
2. ✅ `cleanup.sh` - Automated cleanup script
3. ✅ `PACKAGE_HYGIENE.md` - Comprehensive guide

### What You Should Do
1. ✅ Run `./cleanup.sh` before every release
2. ✅ Use `git archive` to create distributions
3. ✅ Verify archives before publishing
4. ✅ Set up global gitignore on your machine
5. ✅ Add package hygiene to your workflow

### Expected Results
- ✅ No .DS_Store or other system files
- ✅ No Python cache or temp files
- ✅ Smaller, cleaner packages
- ✅ Professional distribution
- ✅ No leaked file system info
- ✅ Better user experience

---

**Remember:** Clean packages = Professional packages = Happy users

For detailed information, see `PACKAGE_HYGIENE.md`.

### PACKAGE_HYGIENE.md

# Package Hygiene Guide

## Excluding Non-Text and System Files

This guide ensures your OpenClaw Twitter package is clean and professional.

## Files to ALWAYS Exclude

### 1. macOS System Files
```
.DS_Store           # Folder metadata
.DS_Store?          # Backup
._*                 # Resource forks
.Spotlight-V100     # Spotlight index
.Trashes            # Trash metadata
```

**Why exclude:** These are macOS-specific metadata files that:
- Leak information about your file system structure
- Cause confusion on other operating systems
- Add unnecessary bloat
- May contain sensitive path information

### 2. Windows System Files
```
Thumbs.db           # Thumbnail cache
Desktop.ini         # Folder customization
$RECYCLE.BIN/       # Recycle bin
```

### 3. Linux System Files
```
*~                  # Backup files
.directory          # KDE folder metadata
```

### 4. Sensitive Files (CRITICAL)
```
.env                # Environment variables
*.key               # API keys
*.pem               # Private keys
credentials.json    # Credentials
secrets.json        # Secrets
config.local.*      # Local configuration
```

**NEVER commit these files - they may contain:**
- AISA_API_KEY
- Twitter passwords
- Proxy credentials
- Database passwords
- API secrets

## Cleaning Your Package

### Before Distribution

```bash
# 1. Remove all .DS_Store files recursively
find . -name ".DS_Store" -type f -delete

# 2. Remove all macOS resource forks
find . -name "._*" -type f -delete

# 3. Remove Windows thumbnail cache
find . -name "Thumbs.db" -type f -delete

# 4. Remove backup files
find . -name "*~" -type f -delete

# 5. Remove Python cache
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -name "*.pyc" -delete
find . -name "*.pyo" -delete

# 6. Verify no credentials are present
grep -r "AISA_API_KEY.*=.*sk-" . 2>/dev/null
grep -r "password.*=.*[^{]" . 2>/dev/null
```

### Automated Cleanup Script

Save as `cleanup.sh`:

```bash
#!/bin/bash
# OpenClaw Twitter - Package Cleanup Script

echo "🧹 Cleaning package..."

# System files
echo "Removing macOS system files..."
find . -name ".DS_Store" -type f -delete
find . -name "._*" -type f -delete
find . -name ".Spotlight-V100" -type d -exec rm -rf {} + 2>/dev/null
find . -name ".Trashes" -type d -exec rm -rf {} + 2>/dev/null

echo "Removing Windows system files..."
find . -name "Thumbs.db" -type f -delete
find . -name "Desktop.ini" -type f -delete

echo "Removing Linux backup files..."
find . -name "*~" -type f -delete

# Python artifacts
echo "Removing Python cache..."
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -name "*.pyc" -delete
find . -name "*.pyo" -delete
find . -name "*.pyd" -delete

# Temporary files
echo "Removing temporary files..."
find . -name "*.tmp" -type f -delete
find . -name "*.temp" -type f -delete
find . -name "*.log" -type f -delete

# Verify
echo "✅ Cleanup complete!"
echo ""
echo "📊 Remaining files:"
find . -type f | wc -l
echo ""
echo "⚠️  Checking for potential secrets..."
if grep -r "sk-[a-zA-Z0-9]" . 2>/dev/null | grep -v ".git" | grep -v "cleanup.sh"; then
    echo "❌ WARNING: Potential API keys found! Review above."
else
    echo "✅ No obvious API keys found"
fi
```

Make it executable:
```bash
chmod +x cleanup.sh
```

## Git Configuration

### Essential .gitignore

Your `.gitignore` file should include:

```gitignore
# System files
.DS_Store
._*
Thumbs.db
Desktop.ini

# Secrets (CRITICAL)
.env
*.key
*.pem
credentials.json
secrets.json

# Python
__pycache__/
*.pyc
venv/

# IDEs
.vscode/
.idea/

# Temporary
*.log
*.tmp
```

### Global Git Ignore (Recommended)

Set up once per machine:

```bash
# Create global gitignore
cat > ~/.gitignore_global << EOF
# macOS
.DS_Store
.AppleDouble
.LSOverride

# Windows
Thumbs.db
Desktop.ini

# IDEs
.vscode/
.idea/
*.swp
EOF

# Configure git to use it
git config --global core.excludesfile ~/.gitignore_global
```

## Pre-Distribution Checklist

Before releasing your package:

- [ ] Run cleanup script
- [ ] Verify .gitignore is present and complete
- [ ] Check for .DS_Store files: `find . -name ".DS_Store"`
- [ ] Check for credentials: `grep -r "sk-" . | grep -v ".git"`
- [ ] Check for hardcoded passwords: `grep -ri "password.*=.*[^{]" .`
- [ ] Review all files: `find . -type f | grep -v ".git"`
- [ ] Test on clean clone: `git clone <repo> test && cd test`
- [ ] Verify package size: `du -sh .`
- [ ] Check file count: `find . -type f | wc -l`

## Archive Creation (Clean)

### Create Clean ZIP

```bash
# Option 1: Using git (cleanest)
git archive --format=zip --output=openclaw-twitter-v1.1.0.zip HEAD

# Option 2: Explicit file inclusion
zip -r openclaw-twitter-v1.1.0.zip \
  README.md \
  SKILL.md \
  SECURITY.md \
  scripts/twitter_client.py \
  .gitignore \
  -x "*.DS_Store" "._*" "__pycache__/*" "*.pyc"
```

### Create Clean Tarball

```bash
# Using git
git archive --format=tar.gz --output=openclaw-twitter-v1.1.0.tar.gz HEAD

# Manual with exclusions
tar czf openclaw-twitter-v1.1.0.tar.gz \
  --exclude=".DS_Store" \
  --exclude="._*" \
  --exclude="__pycache__" \
  --exclude="*.pyc" \
  --exclude=".env" \
  .
```

## Verification

### After Creating Archive

```bash
# Extract to temp location
mkdir temp-verify
unzip openclaw-twitter-v1.1.0.zip -d temp-verify

# Check for system files
find temp-verify -name ".DS_Store"  # Should return nothing
find temp-verify -name "._*"        # Should return nothing

# Check for credentials
grep -r "sk-[a-zA-Z0-9]" temp-verify  # Should return nothing

# Review all files
find temp-verify -type f

# Clean up
rm -rf temp-verify
```

## Common Mistakes

### ❌ Don't Do This

```bash
# Including everything
zip -r package.zip .  # ❌ Includes system files!

# Committing environment files
git add .env  # ❌ Never!

# Leaving debug files
git add debug.log  # ❌ Clean first
```

### ✅ Do This Instead

```bash
# Use git archive
git archive HEAD -o package.zip  # ✅ Clean

# Use .gitignore
echo ".env" >> .gitignore  # ✅ Prevent accidents

# Clean before commit
./cleanup.sh && git add .  # ✅ Clean first
```

## Automation

### Pre-Commit Hook

Create `.git/hooks/pre-commit`:

```bash
#!/bin/bash
# Prevent committing system files

if git diff --cached --name-only | grep -q "\.DS_Store$"; then
    echo "❌ Error: Attempting to commit .DS_Store file"
    echo "Run: find . -name '.DS_Store' -delete"
    exit 1
fi

if git diff --cached --name-only | grep -q "\.env$"; then
    echo "❌ Error: Attempting to commit .env file"
    exit 1
fi

echo "✅ Pre-commit checks passed"
```

Make executable:
```bash
chmod +x .git/hooks/pre-commit
```

## CI/CD Integration

### GitHub Actions Example

```yaml
name: Package Hygiene

on: [push, pull_request]

jobs:
  check-hygiene:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Check for system files
        run: |
          if find . -name ".DS_Store" | grep .; then
            echo "❌ .DS_Store files found"
            exit 1
          fi
          
      - name: Check for credentials
        run: |
          if grep -r "sk-[a-zA-Z0-9]" . | grep -v ".github"; then
            echo "❌ Potential credentials found"
            exit 1
          fi
          
      - name: Verify .gitignore exists
        run: |
          if [ ! -f .gitignore ]; then
            echo "❌ .gitignore missing"
            exit 1
          fi
```

## File Size Guidelines

### Reasonable Package Sizes

- **Minimal:** < 100 KB (just code + docs)
- **Standard:** 100-500 KB (code + docs + examples)
- **Large:** 500 KB - 2 MB (includes assets)
- **Too Large:** > 2 MB (check for bloat)

### Check Your Size

```bash
# Total size
du -sh .

# Size by type
find . -name "*.py" -exec du -ch {} + | tail -1
find . -name "*.md" -exec du -ch {} + | tail -1

# Largest files
find . -type f -exec du -h {} + | sort -rh | head -20
```

## Quick Reference Commands

```bash
# Clean macOS files
find . -name ".DS_Store" -delete

# Clean Windows files
find . -name "Thumbs.db" -delete

# Clean Python cache
find . -name "__pycache__" -exec rm -rf {} + 2>/dev/null

# Check for secrets
grep -r "sk-" . | grep -v ".git"

# Create clean archive
git archive HEAD -o package.zip

# Verify archive
unzip -l package.zip | grep -i "ds_store"  # Should be empty
```

## Summary

**Golden Rules:**
1. ✅ Always use `.gitignore`
2. ✅ Run cleanup before distribution
3. ✅ Use `git archive` for releases
4. ✅ Never commit credentials
5. ✅ Verify archives before publishing

**Result:** Professional, clean packages that respect users and platforms.

---

For questions about package hygiene, see the community guidelines or open an issue.

### QUICK_REFERENCE.md

# OpenClaw Twitter Security Improvements - Quick Reference

## 📦 What You're Getting

Enhanced security version of OpenClaw Twitter skill responding to VirusTotal security scan findings.

## 📁 Files Included

### Core Files (Replace Originals)
1. **README.md** - User-facing documentation with security warnings
2. **SKILL.md** - Skill documentation restructured for security
3. **twitter_client.py** - Python client with runtime warnings

### New Documentation
4. **SECURITY.md** - Comprehensive security guide
5. **SECURITY_IMPROVEMENTS.md** - Detailed change log
6. **DEPLOYMENT_GUIDE.md** - How to deploy these changes
7. **BEFORE_AFTER_COMPARISON.md** - Visual comparison of improvements

### Package Hygiene Files (NEW)
8. **.gitignore** - Excludes system files and secrets
9. **PACKAGE_HYGIENE.md** - Guide for clean packages
10. **cleanup.sh** - Automated cleanup script

## 🎯 Key Improvements At a Glance

| Aspect | Before | After |
|--------|--------|-------|
| **Security Warnings** | Minimal | Prominent throughout |
| **Risk Classification** | None | Clear (Safe vs High Risk) |
| **Documentation** | Basic | Comprehensive + SECURITY.md |
| **Runtime Warnings** | None | Multiple warnings before risky ops |
| **User Guidance** | Limited | Detailed best practices |
| **Incident Response** | None | Complete procedures |

## ⚡ Quick Start

### Option 1: Quick Deployment
```bash
# 0. Clean the package first (IMPORTANT!)
./cleanup.sh

# 1. Backup originals
mkdir -p backups && cp README.md SKILL.md scripts/twitter_client.py backups/

# 2. Deploy improved files
cp README.md SKILL.md .
cp twitter_client.py scripts/
cp SECURITY.md .
cp .gitignore .
cp cleanup.sh .

# 3. Update version
# Edit package.json or setup.py to bump version to 1.1.0

# 4. Verify clean package
find . -name ".DS_Store"  # Should return nothing
```

### Option 2: Review First
1. Read `SECURITY_IMPROVEMENTS.md` for detailed rationale
2. Read `BEFORE_AFTER_COMPARISON.md` for visual comparison
3. Review `DEPLOYMENT_GUIDE.md` for full deployment process
4. Then deploy using Option 1

## 🛡️ Security Improvements Summary

### 1. Documentation Enhancements
- ⚠️ Prominent security notice in README and SKILL.md
- Clear distinction between safe (read) and risky (write) operations
- Visual indicators (✅ safe, ⚠️ risky) throughout
- Comprehensive SECURITY.md guide with threat model

### 2. Code Improvements
- Runtime warnings before any credential transmission
- Security notices in docstrings for risky functions
- Help text clearly marks high-risk operations
- Error messages emphasize security concerns

### 3. User Education
- Explains WHY operations are risky
- Describes specific threat scenarios
- Provides concrete mitigation strategies
- Includes actionable security checklist

### 4. Operational Guidance
- Best practices for safe usage
- Incident response procedures
- Monitoring recommendations
- Account isolation strategies

## 📊 Risk Classification

### ✅ SAFE: Read Operations (Recommended)
- user-info, tweets, search, trends, followers, followings
- No authentication required
- No credentials transmitted
- Use these by default

### ⚠️ HIGH RISK: Write Operations (Use with Caution)
- login, post, like, retweet
- Requires transmitting credentials to third-party API
- Only use with dedicated test accounts
- Assume account may be suspended

## 🎓 User Journey

### For Monitoring/Research Users (95% of use cases)
```
Read README → See "Read operations are safe" 
  → Use search/trends/user-info 
  → No warnings, works great ✅
```

### For Automation Users (5% of use cases)
```
Read all security warnings → Review SECURITY.md 
  → Create dedicated test account 
  → See runtime warnings → Use with caution ⚠️
```

## 📋 Pre-Deployment Checklist

- [ ] Backed up original files
- [ ] Reviewed all security improvements
- [ ] Updated package version number
- [ ] Added SECURITY.md to package distribution
- [ ] Tested that read operations work normally
- [ ] Tested that write operations show warnings
- [ ] Updated ClawHub/marketplace listings
- [ ] Prepared user communication

### Package Hygiene Checklist (NEW)
- [ ] Run `./cleanup.sh` to remove system files
- [ ] Verify no .DS_Store files: `find . -name ".DS_Store"`
- [ ] Verify no credentials: `grep -r "sk-" . | grep -v ".git"`
- [ ] Added .gitignore to package
- [ ] Verified package size is reasonable: `du -sh .`
- [ ] Created clean archive: `git archive HEAD -o package.zip`

## 🔍 What Changed vs Original

### Same Functionality ✓
- All read operations work identically
- All write operations work identically
- API endpoints unchanged
- Pricing unchanged

### Better Disclosure ✓
- Multiple security warnings added
- Clear risk classification
- Comprehensive documentation
- Runtime protection

### Philosophy
**Before:** Features presented equally, minimal warnings
**After:** Safe features promoted, risky features warned

## 📈 Success Metrics

Track these after deployment:
1. Reduced security incidents
2. More informed user questions
3. Higher ratio of read vs write operations
4. Positive feedback on transparency
5. Fewer compromised primary accounts

## ❓ FAQs

**Q: Do I need to remove write operations?**
A: No. They have legitimate uses. Goal is informed consent.

**Q: Will this scare users away?**
A: Some will avoid risky operations - that's the goal! Safe users proceed safely.

**Q: What if users ignore warnings?**
A: We've provided proper disclosure. They accept the risk.

**Q: Should I add technical controls?**
A: Consider: rate limiting, security quiz, monitoring, optional 2FA.

## 🆘 Support

- **Technical Issues:** See DEPLOYMENT_GUIDE.md
- **Security Questions:** See SECURITY.md
- **Change Details:** See SECURITY_IMPROVEMENTS.md
- **Visual Comparison:** See BEFORE_AFTER_COMPARISON.md

## 📜 License

Maintains original license terms. Credit OpenClaw and AIsa teams.

## 🎯 Bottom Line

**The API still transmits credentials for write operations.**

**But now users:**
- ✅ Can't miss the warnings
- ✅ Understand the risks
- ✅ Know how to stay safe
- ✅ Have safer alternatives
- ✅ Can make informed decisions

**Result:** Responsible disclosure protects users and the project.

---

## Next Steps

1. ✅ Review the files (you are here)
2. ⏭️ Read SECURITY_IMPROVEMENTS.md for full details
3. ⏭️ Follow DEPLOYMENT_GUIDE.md to deploy
4. ⏭️ Update ClawHub listing
5. ⏭️ Notify users of security improvements

**Remember:** Transparency > Obscurity. Informed users are safe users.

### README.md

# OpenClaw Twitter 🐦

Twitter/X data and automation for autonomous agents. Powered by AIsa.

## ⚠️ Security Notice

This skill provides two types of operations with different security profiles:

### ✅ Read Operations (SAFE - Recommended)
- User info, tweets, search, trends, followers
- **No authentication required**
- **No credentials transmitted**
- Safe for production use

### ⚠️ Write Operations (HIGH RISK - Use with Extreme Caution)
- Posting tweets, liking, retweeting
- **Requires transmitting sensitive credentials to third-party API**
- Email, password, and proxy are sent to `api.aisa.one`

**⚠️ CRITICAL WARNING**: Write operations involve trusting a third-party service with full account access. While AIsa is a legitimate API provider, this represents significant security risk.

**Strong Recommendations if Using Write Operations:**
- ❌ **NEVER use your primary Twitter account**
- ✅ Create a dedicated automation/test account
- ✅ Use unique passwords not used elsewhere
- ✅ Enable 2FA on your main account
- ✅ Monitor account activity regularly
- ✅ Review AIsa's security policies at [aisa.one](https://aisa.one)
- ✅ Consider using read-only operations only

## Installation

```bash
export AISA_API_KEY="your-key"
```

## Quick Start (Safe Read Operations)

```bash
# Get user info
python scripts/twitter_client.py user-info --username elonmusk

# Search tweets
python scripts/twitter_client.py search --query "AI agents"

# Get trends
python scripts/twitter_client.py trends
```

## Features

### ✅ Read Operations (No Authentication Required)
- User information and profiles
- User tweets and timeline
- Tweet search (latest/top)
- Trending topics
- User followers and followings
- User search

### ⚠️ Write Operations (Authentication Required - High Risk)
- Post tweets
- Like tweets
- Retweet
- Update profile

**See security notice above before using write operations**

## Get API Key

Sign up at [aisa.one](https://aisa.one)

## Links

- [ClawHub](https://www.clawhub.com/aisa-one/openclaw-twitter)
- [API Reference](https://aisa.mintlify.app/api-reference/introduction)

## Security Best Practices

1. **Use read operations by default** - Most use cases don't require write access
2. **Never hardcode credentials** - Use environment variables
3. **Rotate API keys regularly** - Minimize exposure
4. **Monitor usage** - Check your AIsa dashboard for unexpected activity
5. **Separate accounts** - Use different accounts for automation vs personal use
6. **Review before deployment** - Test thoroughly with test accounts first

### SECURITY.md

# Security Guidelines for OpenClaw Twitter

## Overview

This document outlines critical security considerations when using OpenClaw Twitter skill for Twitter/X automation.

## Risk Classification

### ✅ Low Risk: Read Operations (Recommended)

**What they are:**
- User information retrieval
- Tweet search
- Trend monitoring
- Follower/following lists
- User search

**Security profile:**
- No Twitter account credentials required
- Only AIsa API key needed
- No sensitive data transmission
- Safe for production use
- Recommended for 95% of use cases

**Example use cases:**
- Social media monitoring
- Competitive intelligence
- Market research
- Trend analysis
- Influencer tracking

### ⚠️ High Risk: Write Operations (Use with Extreme Caution)

**What they are:**
- Account login
- Posting tweets
- Liking tweets
- Retweeting
- Profile updates

**Security profile:**
- Requires transmitting email + password + proxy to third-party API
- Full account access granted to `api.aisa.one`
- Potential for account suspension
- Potential for credential theft if API is compromised
- Violates Twitter's terms of service regarding credential sharing

**Use only if:**
- You have a legitimate automation need
- You're using a dedicated test/automation account
- You understand and accept all risks
- You've reviewed AIsa's security practices

---

## Critical Security Warnings

### 🚨 Never Use Write Operations With:

❌ **Your primary Twitter account**
- Risk: Complete account compromise
- Impact: Loss of personal account, followers, history

❌ **Verified accounts**
- Risk: Loss of verification status
- Impact: Brand damage, loss of credibility

❌ **High-value accounts**
- Risk: Financial or reputational damage
- Impact: Business disruption

❌ **Accounts with sensitive followers/DMs**
- Risk: Privacy breach
- Impact: Exposure of private communications

❌ **Accounts you cannot afford to lose**
- Risk: Permanent suspension
- Impact: Unrecoverable loss

### ✅ Only Use Write Operations With:

✅ **Dedicated automation accounts**
- Created specifically for testing/automation
- No personal value attached
- Separate from your identity

✅ **Unique passwords**
- Never reuse passwords from other accounts
- Use strong, randomly generated passwords

✅ **Test data only**
- No real followers or connections
- No sensitive information

---

## Threat Model

### Threat 1: Credential Interception

**Risk:** Your Twitter credentials are transmitted to `api.aisa.one`

**Attack scenarios:**
- Man-in-the-middle attack during transmission
- API provider data breach
- Insider threat at API provider
- API account compromise

**Mitigation:**
- Use dedicated accounts with no value
- Use unique passwords
- Never store credentials in code
- Monitor account activity
- Enable 2FA on your real account

### Threat 2: Account Suspension

**Risk:** Twitter detects automation and suspends account

**Attack scenarios:**
- Rate limit violations
- Unusual activity patterns
- Multiple accounts from same IP
- Violation of Twitter ToS

**Mitigation:**
- Use residential proxies
- Respect rate limits
- Gradual ramp-up of activity
- Human-like behavior patterns
- Accept that suspension is possible

### Threat 3: API Key Exposure

**Risk:** Your AIsa API key is exposed or stolen

**Attack scenarios:**
- Code repository leaks
- Log file exposure
- Environment variable leaks
- Shared system access

**Mitigation:**
- Never commit API keys to version control
- Use environment variables
- Rotate keys regularly
- Monitor usage in AIsa dashboard
- Restrict key permissions if possible

### Threat 4: Proxy Security

**Risk:** Proxy credentials or traffic are compromised

**Attack scenarios:**
- Proxy provider logs traffic
- Proxy provider shares data
- Proxy infrastructure compromise

**Mitigation:**
- Use reputable proxy providers
- Understand proxy provider's data retention
- Use HTTPS proxies
- Rotate proxy credentials

---

## Best Practices

### 1. Account Isolation

```
✅ DO:
- Create separate accounts for automation
- Use different emails for each automation account
- Keep personal and automation accounts completely separate

❌ DON'T:
- Use your personal account for any automation
- Connect automation accounts to your identity
- Follow your personal account from automation accounts
```

### 2. Credential Management

```
✅ DO:
- Use environment variables for all credentials
- Generate unique passwords for each account
- Use a password manager
- Enable 2FA on your personal accounts

❌ DON'T:
- Hardcode credentials in scripts
- Reuse passwords across accounts
- Store credentials in plain text files
- Share credentials across systems
```

### 3. API Key Security

```bash
# ✅ GOOD: Use environment variables
export AISA_API_KEY="your-key-here"
python twitter_client.py user-info --username example

# ❌ BAD: Hardcoded in script
api_key = "sk-abc123..."  # Never do this!

# ✅ GOOD: Add to .gitignore
echo "AISA_API_KEY" >> .gitignore
echo ".env" >> .gitignore

# ✅ GOOD: Rotate regularly
# Replace old key with new key every 30-90 days
```

### 4. Monitoring

```
✅ DO:
- Check AIsa dashboard daily for unusual usage
- Monitor automation account activity
- Set up alerts for unexpected charges
- Review account login history

❌ DON'T:
- Ignore usage spikes
- Disable notifications
- Share API keys without monitoring
```

### 5. Rate Limiting

```python
# ✅ GOOD: Respect rate limits
import time

for user in users:
    client.user_info(user)
    time.sleep(1)  # Rate limiting

# ❌ BAD: Aggressive polling
while True:
    client.search("keyword")  # Will get rate limited
```

### 6. Proxy Usage

```
✅ DO:
- Use residential proxies for write operations
- Rotate proxies for different accounts
- Use HTTPS proxies
- Verify proxy provider reputation

❌ DON'T:
- Use free public proxies
- Share proxies across many accounts
- Use proxies from untrusted providers
```

### 7. Error Handling

```python
# ✅ GOOD: Handle errors gracefully
try:
    result = client.send_tweet(username, text)
    if not result.get('success'):
        logger.error(f"Tweet failed: {result.get('error')}")
except Exception as e:
    logger.error(f"API error: {e}")

# ❌ BAD: Ignore errors
result = client.send_tweet(username, text)
# No error checking
```

---

## Compliance Considerations

### Twitter Terms of Service

**Important:** Review Twitter's current ToS regarding:
- Automated account creation
- Bulk operations
- Credential sharing
- API usage limitations

**Note:** Using third-party services to access Twitter may violate ToS even if technically possible.

### Data Protection

If your use case involves personal data:
- Review GDPR/CCPA requirements
- Implement proper data retention policies
- Obtain necessary consents
- Document data processing

### Industry Regulations

For regulated industries:
- Verify compliance with sector-specific rules
- Document security measures
- Implement audit trails
- Consider legal review

---

## Incident Response

### If Your Automation Account Is Suspended

1. **Don't panic** - This is a known risk
2. **Document what happened** - Useful for future reference
3. **Don't attempt to circumvent** - Can lead to IP bans
4. **Accept the loss** - That's why we use dedicated accounts
5. **Review what went wrong** - Improve for next time

### If Your API Key Is Compromised

1. **Immediately revoke the key** in AIsa dashboard
2. **Generate a new key**
3. **Review recent usage** for unauthorized activity
4. **Update all systems** with new key
5. **Investigate how leak occurred**
6. **Implement controls** to prevent recurrence

### If Your Credentials Are Leaked

1. **Change password immediately**
2. **Review account activity** for unauthorized access
3. **Check connected apps** and revoke suspicious ones
4. **Enable 2FA** if not already enabled
5. **Monitor for abuse**

---

## Security Checklist

Before using write operations, verify:

- [ ] I am using a dedicated test/automation account
- [ ] The account has no personal value to me
- [ ] I am using a unique password
- [ ] I understand credentials will be transmitted to third-party
- [ ] I have reviewed AIsa's security practices
- [ ] I have read and accept Twitter's ToS implications
- [ ] I can afford to lose this account
- [ ] I have monitoring in place
- [ ] I am using reputable proxies
- [ ] I have an incident response plan
- [ ] My API keys are stored securely
- [ ] I have not hardcoded any credentials
- [ ] I am prepared for account suspension

---

## Recommended Architecture

### Safe Architecture (Read-Only)

```
┌─────────────┐
│   Your App  │
└──────┬──────┘
       │
       │ (AISA_API_KEY)
       │
       ▼
┌─────────────┐
│  AIsa API   │
└──────┬──────┘
       │
       │ (Read operations)
       │
       ▼
┌─────────────┐
│  Twitter    │
└─────────────┘

Risk Level: LOW ✅
```

### High-Risk Architecture (Write Operations)

```
┌──────────────┐
│  Your App    │
└──────┬───────┘
       │
       │ (AISA_API_KEY + Twitter Credentials)
       │
       ▼
┌──────────────┐      ┌─────────────┐
│  AIsa API    │─────▶│   Proxy     │
└──────────────┘      └──────┬──────┘
                             │
                             ▼
                      ┌─────────────┐
                      │  Twitter    │
                      │ (Test Acct) │
                      └─────────────┘

Risk Level: HIGH ⚠️
```

---

## Resources

- [AIsa Documentation](https://aisa.mintlify.app)
- [AIsa Security Policies](https://aisa.one)
- [Twitter Developer Terms](https://developer.twitter.com/en/developer-terms)
- [OWASP API Security](https://owasp.org/www-project-api-security/)

---

## Disclaimer

This security guide is provided for informational purposes. The authors and AIsa are not liable for:
- Account suspensions
- Data breaches
- Credential theft
- Terms of service violations
- Financial losses
- Any other damages

**Use at your own risk. You are solely responsible for your security posture.**

---

## Questions?

- **API security questions:** Contact AIsa support
- **Account issues:** Contact Twitter support
- **Skill issues:** Open GitHub issue

**Remember:** When in doubt, use read-only operations. They're safe, powerful, and sufficient for most use cases.

### SECURITY_IMPROVEMENTS.md

# Security Improvements Summary

## Response to VirusTotal Security Scan

### Original Issue

VirusTotal flagged the OpenClaw Twitter skill as "suspicious" due to:
1. Explicit handling and transmission of highly sensitive user credentials
2. Sending Twitter account email, password, and proxy in plaintext JSON to third-party service `https://api.aisa.one`
3. Significant security risk even with documented legitimate service design

### Our Response

While the VirusTotal classification is technically accurate (credentials ARE transmitted to a third-party API), we have significantly improved the security posture through:

1. **Enhanced Documentation**
2. **Prominent Security Warnings**
3. **Operational Guidance**
4. **Risk Mitigation Strategies**
5. **Code Improvements**

---

## Changes Made

### 1. README.md Improvements

**Added:**
- ⚠️ Security Notice section at the top
- Clear distinction between safe (read) and risky (write) operations
- Explicit warnings about credential transmission
- Strong recommendations to never use primary accounts
- Security best practices checklist

**Impact:** Users immediately see security warnings before using the tool

### 2. SKILL.md Restructuring

**Changed:**
- Updated title from "Search + Post" to "Search + Monitor" (emphasizes safe operations)
- Updated description to focus on read-only operations
- Added prominent security notice at the top
- Reorganized content to prioritize safe read operations
- Moved write operations to the end with repeated warnings
- Added 🚨 CRITICAL SECURITY WARNING section before write operations
- Included comprehensive disclaimer

**Impact:** Documentation now actively discourages risky operations and educates users

### 3. Python Client Improvements

**Added:**
- Comprehensive security notices in file header docstring
- Docstring security warnings for each write operation method
- `print_security_warning()` function that displays before any write operation
- Help text clearly marking operations as "SAFE" or "⚠️ HIGH RISK"
- Runtime warnings printed to stderr before credential transmission

**Impact:** Users get multiple security warnings at runtime before taking risky actions

### 4. New SECURITY.md Document

**Created comprehensive security guide covering:**
- Risk classification and threat model
- Critical security warnings (what never to do)
- Specific threat scenarios and mitigations
- Best practices for each security domain
- Compliance considerations
- Incident response procedures
- Security checklist
- Recommended architectures

**Impact:** Centralized security resource for users to reference

---

## Key Security Principles Implemented

### 1. Defense in Depth

Multiple layers of warnings:
- Documentation warnings
- Runtime warnings
- Code comments
- Separate security document

### 2. Principle of Least Privilege

- Default recommendation: use read-only operations
- Write operations clearly marked as exceptions
- Guidance to create minimal-privilege accounts

### 3. User Education

- Clear explanation of risks
- Concrete threat scenarios
- Actionable mitigation strategies
- Security checklist

### 4. Transparency

- Honest about credential transmission
- Clear about third-party trust requirements
- Explicit about risks and limitations

### 5. Harm Reduction

- If users must use write operations, provide guidance to minimize damage
- Recommend dedicated test accounts
- Provide incident response procedures

---

## Comparison: Before vs After

### Before

```markdown
## Features

- **Read Operations**: User info, tweets, search, trends, followers, followings
- **Write Operations**: Post tweets, like, retweet (requires login)
```

**Problems:**
- Casual tone treats high-risk operations as normal features
- No security warnings
- Write operations presented equally with safe operations

### After

```markdown
## ⚠️ IMPORTANT SECURITY NOTICE

This skill provides two types of operations:

### ✅ Read Operations (SAFE - Recommended for Most Users)
- User profiles, tweets, search, trends, followers
- **No authentication required**
- **No credentials transmitted**
- **Safe for production use**

### ⚠️ Write Operations (HIGH RISK - Use Only with Dedicated Accounts)
- Posting, liking, retweeting
- **Requires transmitting email + password + proxy to third-party API**
- **Security Risk**: Full account access granted to `api.aisa.one`

**⚠️ CRITICAL**: Never use write operations with your primary Twitter account.
```

**Improvements:**
- Prominent security notice
- Clear risk classification
- Explicit warnings
- Strong recommendations

---

## User Journey Analysis

### Scenario 1: User Wants to Monitor Twitter

**Before:**
- Sees feature list
- Picks either read or write operations casually
- May accidentally use credentials

**After:**
- Immediately sees security notice
- Learns read operations are safe
- Uses read operations confidently
- Never needs credentials

### Scenario 2: User Wants to Post Tweets

**Before:**
- Sees "write operations" feature
- Follows login instructions
- Transmits credentials to API
- Unknown if using main account

**After:**
- Sees multiple security warnings in docs
- Reads about high risk
- Sees runtime warning before credential transmission
- Reminded to use test account only
- Makes informed decision

---

## Addressing VirusTotal Concerns

### Original Concern: "Explicit handling of sensitive credentials"

**Our Response:**
- ✅ We now explicitly warn users about this
- ✅ We educate users about the risks
- ✅ We provide alternatives (read-only operations)
- ✅ We give guidance to minimize harm

### Original Concern: "Transmitting to third-party service"

**Our Response:**
- ✅ We clearly disclose this behavior
- ✅ We explain the trust model
- ✅ We recommend against using valuable accounts
- ✅ We provide security checklist

### Original Concern: "Significant security risk"

**Our Response:**
- ✅ We agree and prominently disclose this
- ✅ We provide risk mitigation strategies
- ✅ We offer safer alternatives
- ✅ We include incident response procedures

---

## What We DID NOT Do (Intentionally)

### We did not remove write operations because:

1. **Legitimate use cases exist** - Some users need automation
2. **Informed consent** - Users can make their own decisions
3. **Harm reduction** - Better to provide safe guidance than drive users to worse alternatives
4. **Transparency** - Removing features doesn't change the underlying API risks

### We did not obfuscate the risks because:

1. **Ethics** - Users deserve to know what they're doing
2. **Legal** - Clear disclosure protects everyone
3. **Practical** - Informed users make better decisions

---

## Recommendations for Users

### ✅ Recommended: Use Read Operations Only

Most use cases (monitoring, research, analysis) don't need write access:

```bash
# Safe and powerful
python twitter_client.py search --query "AI trends"
python twitter_client.py user-info --username researcher
python twitter_client.py trends
```

### ⚠️ If You Must Use Write Operations

Follow this checklist:

1. Create a dedicated test Twitter account
2. Use a unique password
3. Use a reputable proxy service
4. Read SECURITY.md completely
5. Accept that account may be suspended
6. Monitor account activity daily
7. Have incident response plan ready

---

## Deployment Recommendations

### For Package Maintainers

1. Include all security documents in package
2. Display security warning during installation
3. Link to SECURITY.md in installation output
4. Consider requiring explicit opt-in for write operations

### For Documentation Sites

1. Feature security notice prominently
2. Link to SECURITY.md from main page
3. Use visual warnings (⚠️ symbols, colored boxes)
4. Include security checklist in quick-start guide

### For CI/CD

1. Scan for hardcoded credentials
2. Verify environment variable usage
3. Check for API key exposure in logs
4. Audit dependency security

---

## Metrics for Success

How to measure if our improvements are effective:

1. **Reduced incidents** - Fewer reports of compromised primary accounts
2. **Informed users** - Support tickets show understanding of risks
3. **Safer usage patterns** - More read operations vs write operations
4. **Positive feedback** - Users appreciate transparency
5. **Lower risk exposure** - More users using test accounts

---

## Future Improvements

Potential additional security measures:

1. **API-level safeguards**
   - Rate limiting on write operations
   - Account verification before login
   - Anomaly detection

2. **Tool improvements**
   - Interactive security quiz before first write operation
   - Automatic credential strength checking
   - Account monitoring integration

3. **Documentation**
   - Video tutorials on safe usage
   - Case studies of security incidents
   - Regular security advisories

4. **Alternatives**
   - Read-only API option
   - OAuth integration (if Twitter supports)
   - Self-hosted proxy option

---

## Conclusion

The OpenClaw Twitter skill now has significantly improved security posture through:

✅ **Multiple layers of warnings**
✅ **Comprehensive security documentation**
✅ **Clear risk classification**
✅ **Actionable guidance**
✅ **Runtime protections**
✅ **Incident response procedures**

While the fundamental security model (credentials transmitted to third-party) remains unchanged, users are now **fully informed** and **properly guided** to make safe decisions.

The VirusTotal "suspicious" classification is accurate - these operations ARE risky. Our improvement is **not to hide this fact**, but to **educate users** and **provide safer alternatives**.

**Users should prefer read-only operations unless they have a specific, informed need for write access.**

---

## Files Modified/Created

1. ✅ `README_improved.md` - Enhanced README with security warnings
2. ✅ `SKILL_improved.md` - Restructured skill documentation
3. ✅ `twitter_client_improved.py` - Added runtime warnings and security checks
4. ✅ `SECURITY.md` - Comprehensive security guide
5. ✅ `SECURITY_IMPROVEMENTS.md` - This document

## Next Steps

1. Replace original files with improved versions
2. Update package version to reflect security improvements
3. Add SECURITY.md to package distribution
4. Update ClawHub listing with security notice
5. Consider adding security badge to README
6. Monitor user feedback and incidents


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "renning22",
  "slug": "asia-twitter-api-v1",
  "displayName": "Production-ready Twitter/X data and automation for autonomous agents",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770872319452,
    "commit": "https://github.com/openclaw/skills/commit/e654e81cecfe65d9734b19344895a6e9255a30af"
  },
  "history": []
}
```

### cleanup.sh

```shell
#!/bin/bash
# OpenClaw Twitter - Package Cleanup Script
# Removes system files, cache, and temporary files before distribution

set -e  # Exit on error

echo "🧹 OpenClaw Twitter - Package Cleanup"
echo "======================================"
echo ""

# Counter for removed files
count=0

# Function to remove files and count
remove_files() {
    local pattern=$1
    local description=$2
    local found=$(find . -name "$pattern" -type f 2>/dev/null | wc -l)
    
    if [ "$found" -gt 0 ]; then
        echo "🗑️  Removing $description... ($found files)"
        find . -name "$pattern" -type f -delete 2>/dev/null
        count=$((count + found))
    fi
}

# Function to remove directories
remove_dirs() {
    local pattern=$1
    local description=$2
    local found=$(find . -type d -name "$pattern" 2>/dev/null | wc -l)
    
    if [ "$found" -gt 0 ]; then
        echo "🗑️  Removing $description... ($found directories)"
        find . -type d -name "$pattern" -exec rm -rf {} + 2>/dev/null || true
        count=$((count + found))
    fi
}

echo "Cleaning system files..."
echo "------------------------"

# macOS system files
remove_files ".DS_Store" "macOS .DS_Store files"
remove_files "._*" "macOS resource forks"
remove_dirs ".Spotlight-V100" "Spotlight indexes"
remove_dirs ".Trashes" "Trash metadata"
remove_files ".AppleDouble" "AppleDouble files"
remove_files ".LSOverride" "LSOverride files"

# Windows system files
remove_files "Thumbs.db" "Windows thumbnail cache"
remove_files "Desktop.ini" "Windows Desktop.ini"
remove_dirs "\$RECYCLE.BIN" "Recycle bin"
remove_files "ehthumbs.db" "Windows thumbnail cache"

# Linux backup files
remove_files "*~" "Linux backup files"
remove_files ".directory" "KDE directory metadata"

echo ""
echo "Cleaning Python artifacts..."
echo "----------------------------"

# Python cache
remove_dirs "__pycache__" "Python cache directories"
remove_files "*.pyc" "Python compiled files"
remove_files "*.pyo" "Python optimized files"
remove_files "*.pyd" "Python DLL files"
remove_dirs ".pytest_cache" "Pytest cache"
remove_dirs ".tox" "Tox environments"
remove_dirs ".coverage" "Coverage reports"
remove_dirs "htmlcov" "HTML coverage reports"
remove_dirs "*.egg-info" "Egg info"

echo ""
echo "Cleaning temporary files..."
echo "---------------------------"

remove_files "*.tmp" "Temporary files"
remove_files "*.temp" "Temporary files"
remove_files "*.log" "Log files"
remove_files "*.bak" "Backup files"
remove_files "*.backup" "Backup files"
remove_files "*.swp" "Vim swap files"
remove_files "*.swo" "Vim swap files"
remove_files "*.swn" "Vim swap files"

echo ""
echo "Cleaning IDE files..."
echo "---------------------"

remove_dirs ".vscode" "VS Code settings"
remove_dirs ".idea" "IntelliJ IDEA settings"
remove_files "*.sublime-project" "Sublime Text projects"
remove_files "*.sublime-workspace" "Sublime Text workspaces"

echo ""
echo "Cleaning build artifacts..."
echo "---------------------------"

remove_dirs "build" "Build directories"
remove_dirs "dist" "Distribution directories"
remove_dirs ".eggs" "Eggs directories"

echo ""
echo "✅ Cleanup complete!"
echo "===================="
echo "📊 Removed: $count items"
echo ""

# Verify no sensitive data
echo "🔍 Checking for potential secrets..."
echo "-------------------------------------"

secrets_found=false

# Check for API keys (common patterns)
if grep -r "sk-[a-zA-Z0-9]\{20,\}" . 2>/dev/null | grep -v ".git" | grep -v "cleanup.sh" | grep -v "PACKAGE_HYGIENE.md"; then
    echo "⚠️  WARNING: Potential API keys found!"
    secrets_found=true
fi

# Check for hardcoded credentials
if grep -r "password.*=.*['\"][^'\"]*['\"]" . 2>/dev/null | grep -v ".git" | grep -v "cleanup.sh" | grep -v "SECURITY.md" | grep -v "twitter_client.py"; then
    echo "⚠️  WARNING: Potential hardcoded passwords found!"
    secrets_found=true
fi

# Check for .env files
if find . -name ".env" -o -name "*.env" | grep -v ".gitignore"; then
    echo "⚠️  WARNING: Environment files found!"
    secrets_found=true
fi

if [ "$secrets_found" = false ]; then
    echo "✅ No obvious secrets detected"
fi

echo ""
echo "📋 Package summary:"
echo "-------------------"
echo "Total files: $(find . -type f | wc -l)"
echo "Total size:  $(du -sh . | cut -f1)"
echo ""

# List remaining files by type
echo "📁 File types:"
if command -v tree >/dev/null 2>&1; then
    tree -L 2 --dirsfirst
else
    echo ""
    echo "Python files:     $(find . -name "*.py" | wc -l)"
    echo "Markdown files:   $(find . -name "*.md" | wc -l)"
    echo "Other files:      $(find . -type f ! -name "*.py" ! -name "*.md" | wc -l)"
fi

echo ""
echo "💡 Next steps:"
echo "  1. Review the file list above"
echo "  2. If secrets were found, remove them before distribution"
echo "  3. Run: git status"
echo "  4. Create clean archive: git archive HEAD -o package.zip"
echo ""
```

### twitter_client.py

```python
#!/usr/bin/env python3
"""
OpenClaw Twitter - AIsa API Client
Twitter/X data and automation for autonomous agents.

SECURITY NOTICE:
===============
This client provides both READ (safe) and WRITE (high-risk) operations.

READ OPERATIONS (SAFE):
- user-info, tweets, search, trends, followers, followings, user-search
- No authentication required
- No credentials transmitted
- Safe for production use

WRITE OPERATIONS (HIGH RISK):
- login, post, like, retweet
- Requires transmitting email + password + proxy to api.aisa.one
- NEVER use with your primary Twitter account
- Only use with dedicated test/automation accounts
- You assume all responsibility and risk

Usage Examples (Safe Read Operations):
    python twitter_client.py user-info --username <username>
    python twitter_client.py tweets --username <username>
    python twitter_client.py search --query <query> [--type Latest|Top]
    python twitter_client.py trends [--woeid <woeid>]
    python twitter_client.py user-search --keyword <keyword>
    python twitter_client.py followers --username <username>
    python twitter_client.py followings --username <username>

High-Risk Write Operations (Use Only with Test Accounts):
    python twitter_client.py login --username <u> --email <e> --password <p> --proxy <proxy>
    python twitter_client.py post --username <u> --text <text>
    python twitter_client.py like --username <u> --tweet-id <id>
    python twitter_client.py retweet --username <u> --tweet-id <id>
"""

import argparse
import json
import os
import sys
import urllib.request
import urllib.parse
import urllib.error
from typing import Any, Dict, Optional


class TwitterClient:
    """
    OpenClaw Twitter - Twitter/X API Client.
    
    Security Notes:
    - Read operations are safe and require only AISA_API_KEY
    - Write operations transmit credentials to third-party API
    - Never use write operations with primary Twitter accounts
    """
    
    BASE_URL = "https://api.aisa.one/apis/v1"
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the client with an API key.
        
        Args:
            api_key: AIsa API key (defaults to AISA_API_KEY environment variable)
        
        Raises:
            ValueError: If no API key is provided
        """
        self.api_key = api_key or os.environ.get("AISA_API_KEY")
        if not self.api_key:
            raise ValueError(
                "AISA_API_KEY is required. Set it via environment variable or pass to constructor."
            )
    
    def _request(
        self, 
        method: str, 
        endpoint: str, 
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Make an HTTP request to the AIsa API.
        
        Args:
            method: HTTP method (GET or POST)
            endpoint: API endpoint path
            params: URL query parameters
            data: JSON request body
        
        Returns:
            API response as dictionary
        """
        url = f"{self.BASE_URL}{endpoint}"
        
        if params:
            query_string = urllib.parse.urlencode(
                {k: v for k, v in params.items() if v is not None}
            )
            url = f"{url}?{query_string}"
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "User-Agent": "OpenClaw-Twitter/1.0"
        }
        
        request_data = None
        if data:
            request_data = json.dumps(data).encode("utf-8")
        
        if method == "POST" and request_data is None:
            request_data = b"{}"
        
        req = urllib.request.Request(url, data=request_data, headers=headers, method=method)
        
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8")
            try:
                return json.loads(error_body)
            except json.JSONDecodeError:
                return {"success": False, "error": {"code": str(e.code), "message": error_body}}
        except urllib.error.URLError as e:
            return {"success": False, "error": {"code": "NETWORK_ERROR", "message": str(e.reason)}}
    
    # ==================== Read APIs (SAFE) ====================
    
    def user_info(self, username: str) -> Dict[str, Any]:
        """
        Get Twitter user information by username.
        
        This is a SAFE read operation - no authentication required.
        
        Args:
            username: Twitter username (without @)
        
        Returns:
            User profile information
        """
        return self._request("GET", "/twitter/user/info", params={"userName": username})
    
    def user_tweets(self, username: str) -> Dict[str, Any]:
        """
        Get tweets from a specific user.
        
        This is a SAFE read operation - no authentication required.
        
        Args:
            username: Twitter username (without @)
        
        Returns:
            User's recent tweets
        """
        return self._request("GET", "/twitter/user/user_last_tweet", params={"userName": username})
    
    def search(self, query: str, query_type: str = "Latest") -> Dict[str, Any]:
        """
        Search for tweets matching a query.
        
        This is a SAFE read operation - no authentication required.
        
        Args:
            query: Search query string
            query_type: "Latest" or "Top" (default: "Latest")
        
        Returns:
            Search results
        """
        return self._request("GET", "/twitter/tweet/advanced_search", params={
            "query": query,
            "queryType": query_type
        })
    
    def tweet_detail(self, tweet_ids: str) -> Dict[str, Any]:
        """
        Get detailed information about tweets by IDs.
        
        This is a SAFE read operation - no authentication required.
        
        Args:
            tweet_ids: Comma-separated tweet IDs
        
        Returns:
            Tweet details
        """
        return self._request("GET", "/twitter/tweet/tweetById", params={"tweet_ids": tweet_ids})
    
    def trends(self, woeid: int = 1) -> Dict[str, Any]:
        """
        Get current Twitter trending topics.
        
        This is a SAFE read operation - no authentication required.
        
        Args:
            woeid: Where On Earth ID (1 = worldwide, 23424977 = USA)
        
        Returns:
            Trending topics
        """
        return self._request("GET", "/twitter/trends", params={"woeid": woeid})
    
    def user_search(self, keyword: str) -> Dict[str, Any]:
        """
        Search for Twitter users by keyword.
        
        This is a SAFE read operation - no authentication required.
        
        Args:
            keyword: Search keyword
        
        Returns:
            Matching users
        """
        return self._request("GET", "/twitter/user/search_user", params={"keyword": keyword})
    
    def followers(self, username: str) -> Dict[str, Any]:
        """
        Get user followers.
        
        This is a SAFE read operation - no authentication required.
        
        Args:
            username: Twitter username (without @)
        
        Returns:
            User's followers
        """
        return self._request("GET", "/twitter/user/user_followers", params={"userName": username})
    
    def followings(self, username: str) -> Dict[str, Any]:
        """
        Get user followings.
        
        This is a SAFE read operation - no authentication required.
        
        Args:
            username: Twitter username (without @)
        
        Returns:
            Users followed by the specified user
        """
        return self._request("GET", "/twitter/user/user_followings", params={"userName": username})
    
    # ==================== Write APIs (HIGH RISK - V3) ====================
    
    def login(self, username: str, email: str, password: str, proxy: str, totp_code: str = None) -> Dict[str, Any]:
        """
        Login to Twitter account.
        
        ⚠️ HIGH RISK OPERATION ⚠️
        
        This operation transmits your Twitter credentials to api.aisa.one.
        
        SECURITY WARNINGS:
        - NEVER use this with your primary Twitter account
        - Use only with dedicated test/automation accounts
        - Use unique passwords not used elsewhere
        - You assume all responsibility and risk
        
        Args:
            username: Twitter username
            email: Account email
            password: Account password
            proxy: Proxy URL (format: http://user:pass@ip:port)
            totp_code: Optional 2FA TOTP code
        
        Returns:
            Login status (async operation - check status separately)
        """
        print("⚠️  WARNING: Transmitting credentials to third-party API", file=sys.stderr)
        print("⚠️  Ensure you are using a dedicated test account only!", file=sys.stderr)
        
        data = {
            "user_name": username,
            "email": email,
            "password": password,
            "proxy": proxy
        }
        if totp_code:
            data["totp_code"] = totp_code
        return self._request("POST", "/twitter/user_login_v3", data=data)
    
    def get_account(self, username: str) -> Dict[str, Any]:
        """
        Get logged-in account details.
        
        Requires prior login via login() method.
        
        Args:
            username: Twitter username used during login
        
        Returns:
            Account details and login status
        """
        return self._request("GET", "/twitter/get_my_x_account_detail_v3", params={"user_name": username})
    
    def send_tweet(self, username: str, text: str, media_base64: str = None, media_type: str = None) -> Dict[str, Any]:
        """
        Send a tweet.
        
        ⚠️ HIGH RISK OPERATION ⚠️
        
        Requires prior login. Use only with dedicated test accounts.
        
        Args:
            username: Twitter username (must be logged in)
            text: Tweet text
            media_base64: Optional base64-encoded media
            media_type: Optional media MIME type
        
        Returns:
            Tweet post result
        """
        data = {"user_name": username, "text": text}
        if media_base64:
            data["media_data_base64"] = media_base64
        if media_type:
            data["media_type"] = media_type
        return self._request("POST", "/twitter/send_tweet_v3", data=data)
    
    def like(self, username: str, tweet_id: str) -> Dict[str, Any]:
        """
        Like a tweet.
        
        ⚠️ HIGH RISK OPERATION ⚠️
        
        Requires prior login. Use only with dedicated test accounts.
        
        Args:
            username: Twitter username (must be logged in)
            tweet_id: Tweet ID to like
        
        Returns:
            Like operation result
        """
        return self._request("POST", "/twitter/like_tweet_v3", data={
            "user_name": username,
            "tweet_id": tweet_id
        })
    
    def retweet(self, username: str, tweet_id: str) -> Dict[str, Any]:
        """
        Retweet a tweet.
        
        ⚠️ HIGH RISK OPERATION ⚠️
        
        Requires prior login. Use only with dedicated test accounts.
        
        Args:
            username: Twitter username (must be logged in)
            tweet_id: Tweet ID to retweet
        
        Returns:
            Retweet operation result
        """
        return self._request("POST", "/twitter/retweet_v3", data={
            "user_name": username,
            "tweet_id": tweet_id
        })


def print_security_warning():
    """Print security warning for write operations."""
    print("\n" + "="*70, file=sys.stderr)
    print("⚠️  SECURITY WARNING", file=sys.stderr)
    print("="*70, file=sys.stderr)
    print("You are about to use a HIGH RISK write operation.", file=sys.stderr)
    print("", file=sys.stderr)
    print("This will transmit your Twitter credentials to api.aisa.one.", file=sys.stderr)
    print("", file=sys.stderr)
    print("NEVER use this with your primary Twitter account!", file=sys.stderr)
    print("Only use with dedicated test/automation accounts.", file=sys.stderr)
    print("", file=sys.stderr)
    print("You assume all responsibility and risk.", file=sys.stderr)
    print("="*70 + "\n", file=sys.stderr)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="OpenClaw Twitter - Twitter/X data and automation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Security Notice:
  READ operations (user-info, tweets, search, etc.) are SAFE
  WRITE operations (login, post, like, retweet) are HIGH RISK
  
  Never use write operations with your primary Twitter account!
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command")
    
    # ==================== Safe Read Commands ====================
    
    # user-info
    user_info = subparsers.add_parser("user-info", help="Get user information (SAFE)")
    user_info.add_argument("--username", "-u", required=True, help="Twitter username")
    
    # tweets
    tweets = subparsers.add_parser("tweets", help="Get user's tweets (SAFE)")
    tweets.add_argument("--username", "-u", required=True, help="Twitter username")
    
    # search
    search = subparsers.add_parser("search", help="Search tweets (SAFE)")
    search.add_argument("--query", "-q", required=True, help="Search query")
    search.add_argument("--type", "-t", choices=["Latest", "Top"], default="Latest", help="Query type")
    
    # detail
    detail = subparsers.add_parser("detail", help="Get tweets by IDs (SAFE)")
    detail.add_argument("--tweet-ids", "-t", required=True, help="Tweet IDs (comma-separated)")
    
    # trends
    trends = subparsers.add_parser("trends", help="Get trending topics (SAFE)")
    trends.add_argument("--woeid", "-w", type=int, default=1, help="WOEID (1=worldwide)")
    
    # user-search
    user_search = subparsers.add_parser("user-search", help="Search users (SAFE)")
    user_search.add_argument("--keyword", "-k", required=True, help="Search keyword")
    
    # followers
    followers = subparsers.add_parser("followers", help="Get user followers (SAFE)")
    followers.add_argument("--username", "-u", required=True, help="Twitter username")
    
    # followings
    followings = subparsers.add_parser("followings", help="Get user followings (SAFE)")
    followings.add_argument("--username", "-u", required=True, help="Twitter username")
    
    # ==================== High Risk Write Commands ====================
    
    # login
    login = subparsers.add_parser("login", help="Login to Twitter account (⚠️ HIGH RISK)")
    login.add_argument("--username", "-u", required=True, help="Twitter username")
    login.add_argument("--email", "-e", required=True, help="Account email")
    login.add_argument("--password", "-p", required=True, help="Account password")
    login.add_argument("--proxy", required=True, help="Proxy URL")
    login.add_argument("--totp", help="TOTP 2FA code")
    
    # account
    account = subparsers.add_parser("account", help="Check account status")
    account.add_argument("--username", "-u", required=True, help="Twitter username")
    
    # post
    post = subparsers.add_parser("post", help="Send a tweet (⚠️ HIGH RISK)")
    post.add_argument("--username", "-u", required=True, help="Twitter username")
    post.add_argument("--text", "-t", required=True, help="Tweet text")
    post.add_argument("--media", help="Base64 encoded media")
    post.add_argument("--media-type", choices=["image/jpeg", "image/png", "image/gif", "video/mp4"])
    
    # like
    like = subparsers.add_parser("like", help="Like a tweet (⚠️ HIGH RISK)")
    like.add_argument("--username", "-u", required=True, help="Twitter username")
    like.add_argument("--tweet-id", "-t", required=True, help="Tweet ID")
    
    # retweet
    retweet = subparsers.add_parser("retweet", help="Retweet a tweet (⚠️ HIGH RISK)")
    retweet.add_argument("--username", "-u", required=True, help="Twitter username")
    retweet.add_argument("--tweet-id", "-t", required=True, help="Tweet ID")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Show security warning for write operations
    if args.command in ["login", "post", "like", "retweet"]:
        print_security_warning()
    
    try:
        client = TwitterClient()
    except ValueError as e:
        print(json.dumps({"success": False, "error": {"code": "AUTH_ERROR", "message": str(e)}}))
        sys.exit(1)
    
    result = None
    
    # Execute command
    if args.command == "user-info":
        result = client.user_info(args.username)
    elif args.command == "tweets":
        result = client.user_tweets(args.username)
    elif args.command == "search":
        result = client.search(args.query, args.type)
    elif args.command == "detail":
        result = client.tweet_detail(args.tweet_ids)
    elif args.command == "trends":
        result = client.trends(args.woeid)
    elif args.command == "user-search":
        result = client.user_search(args.keyword)
    elif args.command == "followers":
        result = client.followers(args.username)
    elif args.command == "followings":
        result = client.followings(args.username)
    elif args.command == "login":
        result = client.login(args.username, args.email, args.password, args.proxy, args.totp)
    elif args.command == "account":
        result = client.get_account(args.username)
    elif args.command == "post":
        result = client.send_tweet(args.username, args.text, args.media, args.media_type)
    elif args.command == "like":
        result = client.like(args.username, args.tweet_id)
    elif args.command == "retweet":
        result = client.retweet(args.username, args.tweet_id)
    
    if result:
        output = json.dumps(result, indent=2, ensure_ascii=False)
        try:
            print(output)
        except UnicodeEncodeError:
            print(json.dumps(result, indent=2, ensure_ascii=True))
        sys.exit(0 if result.get("success", True) else 1)


if __name__ == "__main__":
    main()
```

