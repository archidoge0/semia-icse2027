---
name: whoop
description: Fetch and analyze Whoop recovery, strain, sleep, and HRV data via the Whoop API. Use when the user asks about their Whoop metrics, recovery status, sleep quality, daily strain, HRV trends, workout data, or wants health/training insights based on Whoop data. Also use for daily morning briefings, weekly analysis, trend tracking, or real-time health alerts.
---

# Whoop Integration

Interact with the Whoop API to fetch and analyze recovery, strain, sleep, HRV, and workout data.

## Quick Start

### First-time Setup

**Prerequisites:**
- Python 3.7+
- `requests` library: `pip install requests`

**Step 1: Create Whoop Developer App**

1. Go to https://app.whoop.com/ → Settings → Developer
2. Click "Create Application"
3. Fill in the required fields:
   - **Application Name**: Your choice (e.g., "Personal Whoop Assistant")
   - **Privacy Policy URL**: You need a public URL (see options below)
   - **Redirect URI**: You need a callback URL (see options below)
   - **Webhook URL**: Leave blank (optional for basic usage)
4. Save your **Client ID** and **Client Secret** (keep these private!)

**Privacy Policy & Redirect URI Options:**

*Option A - Quick GitHub Pages Setup:*
1. Create a GitHub repo (e.g., `whoop-oauth`)
2. Add the privacy/redirect HTML files from `references/oauth-pages/`
3. Enable GitHub Pages in repo settings
4. Use URLs like:
   - Privacy: `https://yourusername.github.io/whoop-oauth/privacy.html`
   - Redirect: `https://yourusername.github.io/whoop-oauth/redirect.html`

*Option B - Use your own domain:*
- Host the HTML files on your existing website

*Option C - Local testing only:*
- Privacy: `http://localhost/privacy.html` (Whoop may not accept this)
- Redirect: `http://localhost:8080/callback`

**Step 2: Complete OAuth Flow**

1. Create `whoop-config.json` with your app credentials:
   ```json
   {
     "client_id": "your-client-id-here",
     "client_secret": "your-client-secret-here",
     "redirect_uri": "https://yourusername.github.io/whoop-oauth/redirect.html"
   }
   ```

2. Generate authorization URL and authorize:
   ```bash
   python3 scripts/whoop_oauth.py --config whoop-config.json
   ```

3. Click the authorization URL, log in to Whoop, and authorize

4. Copy the authorization code from the redirect page

5. Exchange code for access token:
   ```bash
   python3 scripts/whoop_oauth.py --config whoop-config.json exchange <CODE>
   ```

6. Token is automatically saved to `~/.whoop_token`

**Step 3: Test Connection**
```bash
python3 scripts/whoop_client.py --action profile
```

You should see your Whoop profile information!

### Common Commands

**Today's summary** (recovery + sleep + strain):
```bash
python3 scripts/whoop_client.py --action today
```

**Specific metrics:**
```bash
# Recovery data (last 7 days)
python3 scripts/whoop_client.py --action recovery --days 7

# Sleep data
python3 scripts/whoop_client.py --action sleep --days 7

# Cycle data (strain, HRV, calories)
python3 scripts/whoop_client.py --action cycle --days 7

# Workout history
python3 scripts/whoop_client.py --action workout --days 10
```

**Get raw JSON** (for parsing/analysis):
```bash
python3 scripts/whoop_client.py --action today --json
```

## Analysis Workflows

### Morning Briefing

1. Fetch today's data:
   ```bash
   python3 scripts/whoop_client.py --action today --json
   ```

2. Analyze and provide insights:
   - **Recovery score**: Green (67-100%), Yellow (34-66%), Red (0-33%)
   - **HRV**: Compare to user's baseline (track trends, not absolute values)
   - **Sleep**: Check duration, quality, debt/credit
   - **Recommendations**: Based on recovery, suggest high/moderate/low strain day

Example briefing:
> "🔋 Recovery: 85% (Green) - Your body is well-recovered!
> 
> 📊 HRV: 68ms (up 8% from baseline)
> ❤️ RHR: 52 bpm (stable)
> 
> 😴 Sleep: 8.2 hours, 92% performance
> 
> 💪 Ready for a high-strain day. Go crush that workout!"

### Weekly Analysis

1. Fetch week of data:
   ```bash
   python3 scripts/whoop_client.py --action recovery --days 7 --json
   python3 scripts/whoop_client.py --action sleep --days 7 --json
   python3 scripts/whoop_client.py --action cycle --days 7 --json
   ```

2. Identify trends:
   - HRV trend (increasing/decreasing)
   - Sleep consistency
   - Strain vs recovery balance
   - Patterns (e.g., low recovery after high strain days)

3. Provide recommendations:
   - Adjust training load
   - Improve sleep habits
   - Plan recovery days

### Real-time Alerts

Monitor for warning signs:
- **HRV drops >20% from baseline** → Consider rest day
- **Recovery <33% for 2+ consecutive days** → Prioritize recovery
- **Sleep performance <50% for 3+ days** → Focus on sleep
- **High strain (>17) with low recovery (<40%)** → Risk of overtraining

## Data Interpretation Guide

For detailed metric interpretation and optimal ranges, see `references/whoop-api.md`.

**Key principles:**
- **Track trends, not absolute values** - HRV/RHR baselines vary by individual
- **Match strain to recovery** - High recovery = can handle high strain
- **Consistency matters** - Regular sleep schedule improves recovery
- **Listen to your body** - Metrics are guides, not rules

## Troubleshooting

### Setup Issues

**"Privacy Policy URL must be HTTPS"**:
- Whoop requires HTTPS URLs (not HTTP)
- Use GitHub Pages, Netlify, or your own HTTPS domain
- Local URLs (`localhost`) won't work for production apps

**"Redirect URI mismatch"**:
- The redirect URI must match EXACTLY what you configured in Whoop
- Check for trailing slashes, http vs https, etc.
- Example: `https://example.com/redirect.html` ≠ `https://example.com/redirect.html/`

**OAuth code expired**:
- Authorization codes expire quickly (usually within 10 minutes)
- Generate a new auth URL and try again immediately

### API Issues

**401 Unauthorized**:
- Token expired → Re-run OAuth flow to get a new token
- Invalid token → Check `~/.whoop_token` file exists and contains valid token
- Wrong scopes → Make sure you authorized all required scopes

**404 Not Found** (for sleep/cycle endpoints):
- Some endpoints may not be available depending on API version
- Check Whoop developer docs for current endpoint structure
- Try fetching recovery data which includes sleep-related metrics

**No data returned**:
- Whoop needs to be synced recently (open Whoop app to sync)
- Check date range (data only available for dates when you wore Whoop)
- New users may have limited historical data

**Rate limit errors**:
- Default limits: 10,000/day, 100/minute
- Spread out requests if hitting limits
- Use pagination (`next_token`) for large data fetches

### Data Issues

**Missing metrics**:
- Some metrics require Whoop 4.0 (older devices have limited data)
- Sleep data delayed ~1-2 hours after waking (processing time)
- Recovery score requires previous night's sleep to be processed

**Unexpected values**:
- HRV and RHR vary by individual - track trends, not absolute values
- Recovery score can be affected by alcohol, illness, stress
- Strain accumulates throughout the day (starts low in morning)

### Getting Help

1. Check Whoop Developer Docs: https://developer.whoop.com/
2. Review your app settings: https://app.whoop.com/settings/developer
3. Test with Whoop's API explorer (if available)
4. Verify your token with `--action profile` (simplest endpoint)

## [Additional Markdown]

### README.md

# Whoop Integration Skill for Clawdbot

Complete Whoop API integration for tracking recovery, sleep, strain, HRV, and getting personalized health insights.

## Features

✅ **Complete v2 API Coverage** - All working Whoop API v2 endpoints
✅ **Automatic Token Refresh** - No more hourly re-authorization!
✅ **Morning Briefings** - Personalized daily health summary
✅ **Sleep Analytics** - Duration, performance, quality, sleep stages
✅ **Recovery Tracking** - HRV, RHR, SpO2, skin temperature
✅ **Strain Monitoring** - Daily load, calories, heart rate zones
✅ **Workout History** - Sports, strain, distance, altitude

## Quick Start

### 1. Install

```bash
# Download the skill
curl -O https://github.com/vraj1512/whoop-clawdbot-skill/releases/latest/download/whoop.skill

# Or clone this repo
git clone https://github.com/vraj1512/whoop-clawdbot-skill.git
```

### 2. Create Whoop Developer App

1. Go to https://app.whoop.com/ → Settings → Developer
2. Create a new application
3. Use the OAuth pages from `references/oauth-pages/` (see instructions there)
4. Save your Client ID and Client Secret

### 3. Authorize

```bash
# Create config
cat > whoop-config.json <<EOF
{
  "client_id": "your-client-id",
  "client_secret": "your-client-secret",
  "redirect_uri": "https://yourdomain.com/redirect.html"
}
EOF

# Generate auth URL
python3 scripts/whoop_oauth.py --config whoop-config.json

# Click the URL, authorize, and exchange the code
python3 scripts/whoop_oauth.py --config whoop-config.json exchange <CODE>
```

### 4. Use It!

```bash
# Get today's summary
python3 scripts/whoop_client.py --action today

# Morning briefing
python3 scripts/morning_briefing.py

# Get specific data
python3 scripts/whoop_client.py --action recovery --days 7
python3 scripts/whoop_client.py --action sleep --days 7
python3 scripts/whoop_client.py --action workout --days 30
```

## Token Auto-Refresh

**No more hourly re-authorization!** The skill automatically refreshes your access token using the refresh token. Your token stays valid indefinitely.

If you ever need to manually refresh:
```bash
python3 scripts/whoop_oauth.py refresh
```

## API Endpoints Supported

- ✅ Profile - User information
- ✅ Recovery - HRV, RHR, recovery scores (collection & by cycle)
- ✅ Cycle - Daily strain data (collection & by ID)
- ✅ Sleep - Sleep analytics (collection, by ID, by cycle)
- ✅ Workout - Workout history (collection & by ID)

## Requirements

- Python 3.7+
- `requests` library: `pip install requests`
- Whoop account with data to track

## Rate Limits

- API Day Limit: 10,000 calls/day
- API Minute Limit: 100 calls/min
- This skill uses ~20 calls/day max (0.2% of limit)

## Documentation

- **SKILL.md** - Complete setup guide and workflows
- **references/whoop-api.md** - API reference and data interpretation
- **references/oauth-pages/README.md** - OAuth page deployment guide

## Publishing to ClawdHub

See [PUBLISHING_WHOOP_SKILL.md](../../PUBLISHING_WHOOP_SKILL.md) for instructions.

## License

MIT

## Credits

Created for the Clawdbot community by Henry (@emeraldhorizonllc)

## Support

- Whoop Developer Docs: https://developer.whoop.com/
- ClawdHub: https://clawdhub.com
- Issues: https://github.com/vraj1512/whoop-clawdbot-skill/issues

### references/oauth-pages/README.md

# OAuth Pages for Whoop Integration

These HTML files are required when creating a Whoop Developer Application.

## Files

- **privacy.html** - Privacy policy page (required by Whoop)
- **redirect.html** - OAuth callback/redirect page (receives authorization code)

## How to Use

### Option 1: GitHub Pages (Recommended)

1. Create a new public GitHub repository (e.g., `whoop-oauth`)
2. Upload both HTML files to the repository
3. Go to Settings → Pages
4. Enable GitHub Pages (source: main branch, root folder)
5. Your URLs will be:
   - Privacy: `https://yourusername.github.io/whoop-oauth/privacy.html`
   - Redirect: `https://yourusername.github.io/whoop-oauth/redirect.html`

### Option 2: Your Own Domain

1. Upload both files to your web server
2. Make them publicly accessible
3. Use your domain URLs (must be HTTPS)

### Option 3: Netlify/Vercel (Free hosting)

1. Create account on Netlify or Vercel
2. Upload files or connect GitHub repo
3. Use the provided URLs

## Using in Whoop App

When creating your Whoop Developer Application at https://app.whoop.com/settings/developer:

- **Privacy Policy URL**: Your `privacy.html` URL
- **Redirect URI**: Your `redirect.html` URL

## Customization

Feel free to customize the HTML files:
- Update branding/colors
- Add your own contact info
- Modify the privacy policy text (while keeping it accurate)

The redirect page automatically:
- Extracts the authorization code from the URL
- Displays it to the user
- Auto-copies it to clipboard
- Handles OAuth errors

### references/whoop-api.md

# Whoop API Reference

## Authentication

Whoop uses OAuth 2.0 for authentication. To get an API token:

1. Go to https://app.whoop.com/
2. Navigate to Settings → Developer
3. Create a new application
4. Complete OAuth flow to get access token
5. Store token in `~/.whoop_token` or set `WHOOP_API_TOKEN` environment variable

Token refresh is required when token expires (check API response for 401 errors).

## API Endpoints

Base URL: `https://api.prod.whoop.com/developer/v2`
Activity Base URL: `https://api.prod.whoop.com/developer/v2/activity`

### Profile
- **GET** `/user/profile/basic` - Get user profile information

### Body Measurement
- **GET** `/user/body_measurement` - ⚠️ Not available in v2 (may be v1-only or deprecated)
- Would return: height, weight, max heart rate

### Recovery
- **GET** `/recovery` - Get recovery scores and metrics (collection)
- **GET** `/recovery/{cycleId}` - ⚠️ Not available in v2 (use collection endpoint instead)
- Query params: `start`, `end`, `limit`
- Returns: Recovery score, HRV, RHR, skin temp, SpO2

### Sleep
- **GET** `/activity/sleep` - Get sleep data (note: under /activity/)
- Query params: `start`, `end`, `limit`
- Returns: Sleep performance, duration, quality, stages, sleep debt

### Cycle
- **GET** `/cycle` - Get physiological cycle data (daily strain)
- Query params: `start`, `end`, `limit`
- Returns: Strain score, calories, avg HR, max HR

### Workout
- **GET** `/activity/workout` - Get workout activities (note: under /activity/)
- Query params: `start`, `end`, `limit`
- Returns: Workout type, strain, duration, HR data, distance

## Data Interpretation

### Recovery Score (0-100%)
- **Green (67-100%)**: Body is well-recovered, ready for high strain
- **Yellow (34-66%)**: Adequate recovery, moderate strain recommended
- **Red (0-33%)**: Body needs rest, prioritize recovery

**Key metrics:**
- **HRV (Heart Rate Variability)**: Higher = better recovery. Baseline varies by individual (30-100ms typical)
- **RHR (Resting Heart Rate)**: Lower = better recovery. Track trends, not absolute values
- **Respiratory Rate**: 12-20 breaths/min typical. Elevated = potential stress/illness
- **Skin Temperature**: Deviation from baseline can indicate illness/stress

### Sleep Performance (0-100%)
- Based on sleep need vs actual sleep duration
- **Debt/Credit**: Running sleep debt reduces performance over time
- **Quality**: REM and SWS (slow-wave sleep) percentage
- **Consistency**: Regular sleep schedule improves recovery

**Optimal sleep:**
- 7-9 hours total
- 20-25% REM sleep
- 15-20% slow-wave sleep (SWS)
- <30 min awake time

### Strain Score (0-21)
- Cumulative cardiovascular load for the day
- **0-9**: Light day (rest/recovery)
- **10-13**: Moderate strain
- **14-17**: High strain
- **18-21**: All-out effort

**Optimal strain:**
- Match strain to recovery (high recovery = can handle high strain)
- Avoid consecutive high-strain days without adequate recovery
- Average 12-15 strain is typical for active individuals

### Trends to Watch

**Positive trends:**
- HRV increasing over weeks
- RHR decreasing or stable
- Consistent sleep schedule
- Recovery matching or exceeding strain

**Warning signs:**
- HRV dropping significantly (>15% below baseline)
- RHR elevated for multiple days
- Sleep debt accumulating
- Low recovery with high strain demands

## Common Use Cases

### Morning Briefing
```python
data = client.get_today_summary()
# Check recovery, sleep, current strain
# Provide recommendations based on metrics
```

### Weekly Analysis
```python
recovery = client.get_recovery(limit=7)
sleep = client.get_sleep(limit=7)
# Analyze trends, identify patterns
# Suggest adjustments to training/sleep
```

### Real-time Alerts
- HRV drops >20% from baseline → Consider rest day
- Sleep performance <50% for 3+ days → Prioritize sleep
- Strain >18 with recovery <33% → Warning about overtraining


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vraj1512",
  "slug": "whoop-openclaw-skill",
  "displayName": "Whoop Openclaw Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771530586653,
    "commit": "https://github.com/openclaw/skills/commit/06da0776ab208e850c252be20500578a5cb9bd02"
  },
  "history": []
}
```

### references/oauth-pages/privacy.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Privacy Policy - Whoop Integration</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            line-height: 1.6;
            color: #333;
        }
        h1 { color: #000; }
        h2 { color: #555; margin-top: 30px; }
        .updated { color: #999; font-size: 0.9em; }
    </style>
</head>
<body>
    <h1>Privacy Policy</h1>
    <p class="updated">Last Updated: January 28, 2026</p>
    
    <h2>Overview</h2>
    <p>This Whoop integration is for personal use only by the account owner. This application connects to your Whoop account to fetch and analyze your health and fitness data.</p>
    
    <h2>Data Collection</h2>
    <p>This application accesses the following data from your Whoop account:</p>
    <ul>
        <li>Recovery scores and metrics (HRV, resting heart rate, respiratory rate)</li>
        <li>Sleep data (duration, quality, sleep stages)</li>
        <li>Strain and activity data</li>
        <li>Workout information</li>
        <li>Basic profile information</li>
    </ul>
    
    <h2>Data Usage</h2>
    <p>Your Whoop data is used exclusively to:</p>
    <ul>
        <li>Provide personalized health and fitness insights</li>
        <li>Generate daily summaries and reports</li>
        <li>Track trends and patterns in your recovery and performance</li>
        <li>Send notifications and alerts based on your metrics</li>
    </ul>
    
    <h2>Data Storage</h2>
    <p>All data is stored locally on your private server. No data is shared with third parties, sold, or used for marketing purposes.</p>
    
    <h2>Data Security</h2>
    <p>Your Whoop API credentials and data are stored securely on your private infrastructure with appropriate access controls.</p>
    
    <h2>Data Retention</h2>
    <p>Data is retained only as long as needed for providing the service. You can revoke access at any time through your Whoop account settings.</p>
    
    <h2>Third-Party Access</h2>
    <p>No third parties have access to your Whoop data. This is a private, personal integration.</p>
    
    <h2>Your Rights</h2>
    <p>You have the right to:</p>
    <ul>
        <li>Revoke application access at any time</li>
        <li>Request deletion of stored data</li>
        <li>Access all data collected about you</li>
    </ul>
    
    <h2>Changes to This Policy</h2>
    <p>This policy may be updated to reflect changes in data practices. The "Last Updated" date will be revised accordingly.</p>
    
    <h2>Contact</h2>
    <p>This is a personal application. For questions or concerns about this integration, contact the account owner directly.</p>
    
    <p><em>Note: This integration is not affiliated with, endorsed by, or officially connected to Whoop. Whoop is a registered trademark of WHOOP, Inc.</em></p>
</body>
</html>
```

### references/oauth-pages/redirect.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Whoop OAuth - Authorization Complete</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 600px;
            margin: 60px auto;
            padding: 40px;
            text-align: center;
            background: #f5f5f5;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 { color: #000; margin-bottom: 20px; }
        .success { color: #28a745; font-size: 48px; margin-bottom: 20px; }
        .code-box {
            background: #f8f9fa;
            border: 1px solid #dee2e6;
            border-radius: 6px;
            padding: 20px;
            margin: 20px 0;
            font-family: 'Courier New', monospace;
            word-break: break-all;
            text-align: left;
        }
        .copy-btn {
            background: #007bff;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 10px;
        }
        .copy-btn:hover { background: #0056b3; }
        .copy-btn:active { background: #004085; }
        .instructions {
            text-align: left;
            margin-top: 30px;
            padding: 20px;
            background: #e7f3ff;
            border-radius: 6px;
        }
        .error { color: #dc3545; }
        .label { font-weight: bold; margin-bottom: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="success">✓</div>
        <h1>Authorization Successful!</h1>
        <p>You've successfully authorized the Whoop integration.</p>
        
        <div id="authCode" style="display:none;">
            <div class="label">Authorization Code:</div>
            <div class="code-box" id="codeDisplay"></div>
            <button class="copy-btn" onclick="copyCode()">Copy Code</button>
        </div>
        
        <div id="authToken" style="display:none;">
            <div class="label">Access Token:</div>
            <div class="code-box" id="tokenDisplay"></div>
            <button class="copy-btn" onclick="copyToken()">Copy Token</button>
        </div>
        
        <div id="errorMessage" class="error" style="display:none;"></div>
        
        <div class="instructions">
            <strong>Next Steps:</strong>
            <ol>
                <li>Copy the code/token above</li>
                <li>Send it to your assistant via Telegram/WhatsApp</li>
                <li>Your assistant will configure the integration</li>
                <li>You can close this page</li>
            </ol>
        </div>
    </div>

    <script>
        // Parse URL parameters
        const urlParams = new URLSearchParams(window.location.search);
        const code = urlParams.get('code');
        const token = urlParams.get('access_token');
        const error = urlParams.get('error');
        const errorDescription = urlParams.get('error_description');

        if (error) {
            document.getElementById('errorMessage').style.display = 'block';
            document.getElementById('errorMessage').textContent = 
                `Error: ${error}${errorDescription ? ' - ' + errorDescription : ''}`;
            document.querySelector('.success').textContent = '✗';
            document.querySelector('.success').style.color = '#dc3545';
            document.querySelector('h1').textContent = 'Authorization Failed';
        } else if (code) {
            document.getElementById('authCode').style.display = 'block';
            document.getElementById('codeDisplay').textContent = code;
        } else if (token) {
            document.getElementById('authToken').style.display = 'block';
            document.getElementById('tokenDisplay').textContent = token;
        } else {
            document.getElementById('errorMessage').style.display = 'block';
            document.getElementById('errorMessage').textContent = 
                'No authorization code or token found in the URL.';
        }

        function copyCode() {
            const code = document.getElementById('codeDisplay').textContent;
            navigator.clipboard.writeText(code).then(() => {
                const btn = document.querySelector('.copy-btn');
                const originalText = btn.textContent;
                btn.textContent = 'Copied!';
                setTimeout(() => btn.textContent = originalText, 2000);
            });
        }

        function copyToken() {
            const token = document.getElementById('tokenDisplay').textContent;
            navigator.clipboard.writeText(token).then(() => {
                const btn = document.querySelectorAll('.copy-btn')[1];
                const originalText = btn.textContent;
                btn.textContent = 'Copied!';
                setTimeout(() => btn.textContent = originalText, 2000);
            });
        }

        // Auto-copy if code is present
        if (code || token) {
            setTimeout(() => {
                if (code) copyCode();
                if (token) copyToken();
            }, 500);
        }
    </script>
</body>
</html>
```

### scripts/morning_briefing.py

```python
#!/usr/bin/env python3
"""
Generate a morning briefing from Whoop data
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from whoop_client import WhoopClient

def get_morning_briefing():
    """Generate morning briefing"""
    client = WhoopClient()
    
    # Get recent recovery, cycle, and sleep data
    recovery_data = client.get_recovery(limit=1)
    cycle_data = client.get_cycle(limit=1)
    sleep_data = client.get_sleep(limit=1)
    
    if not recovery_data.get('records') or not cycle_data.get('records'):
        return "❌ No Whoop data available yet. Make sure your Whoop is synced!"
    
    recovery = recovery_data['records'][0]
    cycle = cycle_data['records'][0]
    sleep = sleep_data['records'][0] if sleep_data.get('records') else None
    
    # Extract recovery metrics
    rec_score = recovery['score']
    recovery_pct = rec_score.get('recovery_score', 0)
    hrv = rec_score.get('hrv_rmssd_milli', 0)
    rhr = rec_score.get('resting_heart_rate', 0)
    spo2 = rec_score.get('spo2_percentage', 0)
    skin_temp = rec_score.get('skin_temp_celsius', 0)
    
    # Extract strain metrics
    strain_score = cycle['score']
    strain = strain_score.get('strain', 0)
    calories = strain_score.get('kilojoule', 0) / 4.184  # Convert to kcal
    avg_hr = strain_score.get('average_heart_rate', 0)
    max_hr = strain_score.get('max_heart_rate', 0)
    
    # Determine recovery status
    if recovery_pct >= 67:
        rec_status = "🟢 GREEN"
        rec_msg = "Your body is well-recovered and ready for high strain!"
    elif recovery_pct >= 34:
        rec_status = "🟡 YELLOW"
        rec_msg = "Moderate recovery. Go for moderate intensity today."
    else:
        rec_status = "🔴 RED"
        rec_msg = "Your body needs rest. Prioritize recovery today."
    
    # Sleep metrics
    sleep_info = ""
    if sleep:
        sleep_score = sleep.get('score', {})
        stage_summary = sleep_score.get('stage_summary', {})
        total_bed = stage_summary.get('total_in_bed_time_milli', 0)
        hours = total_bed / (1000 * 60 * 60) if total_bed else 0
        perf = sleep_score.get('sleep_performance_percentage', 0)
        quality = sleep_score.get('sleep_quality_percentage', 0)
        
        sleep_info = f"""
**😴 Last Night's Sleep:**
• Duration: {hours:.1f} hours
• Performance: {perf:.0f}%
• Quality: {quality:.0f}%
"""
    
    # Build briefing
    briefing = f"""
🔥 **Good Morning! Here's Your Whoop Briefing**

**🔋 RECOVERY: {recovery_pct:.0f}%** {rec_status}
{rec_msg}

**📊 Key Metrics:**
• HRV: {hrv:.1f} ms
• Resting HR: {rhr:.0f} bpm
• SpO2: {spo2:.1f}%
• Skin Temp: {skin_temp:.1f}°C
{sleep_info}
**💪 Yesterday's Strain: {strain:.1f}**
• Calories: {calories:.0f} kcal
• Avg HR: {avg_hr:.0f} bpm
• Max HR: {max_hr:.0f} bpm

**💡 Recommendation:**
"""
    
    # Add recommendation based on recovery
    if recovery_pct >= 67:
        briefing += "Perfect day for a challenging workout or important meeting. Your body is primed!"
    elif recovery_pct >= 50:
        briefing += "Solid recovery. You can handle moderate intensity work and exercise."
    elif recovery_pct >= 34:
        briefing += "Recovery is adequate but not optimal. Consider lighter activities."
    else:
        briefing += "Focus on recovery today - light movement, good nutrition, and extra sleep tonight."
    
    return briefing

if __name__ == "__main__":
    try:
        print(get_morning_briefing())
    except Exception as e:
        print(f"Error generating briefing: {e}", file=sys.stderr)
        sys.exit(1)
```

### scripts/whoop_client.py

```python
#!/usr/bin/env python3
"""
Whoop API client for fetching recovery, strain, sleep, and HRV data.
"""

import os
import sys
import json
import argparse
from datetime import datetime, timedelta
from pathlib import Path

try:
    import requests
except ImportError:
    print("Error: requests library not installed. Run: pip install requests", file=sys.stderr)
    sys.exit(1)

class WhoopClient:
    """Client for interacting with Whoop API v2"""
    
    BASE_URL = "https://api.prod.whoop.com/developer/v2"
    ACTIVITY_BASE_URL = "https://api.prod.whoop.com/developer/v2/activity"
    
    def __init__(self, token_file=None):
        """Initialize client with API token from file or environment"""
        self.token_file = token_file or os.path.expanduser("~/.whoop_token")
        self.token = self._load_token()
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }
    
    def _load_token(self):
        """Load API token from file or environment"""
        # Try file first
        if os.path.exists(self.token_file):
            with open(self.token_file, 'r') as f:
                return f.read().strip()
        
        # Try environment variable
        token = os.getenv('WHOOP_API_TOKEN')
        if token:
            return token
        
        raise ValueError(f"No Whoop API token found. Set WHOOP_API_TOKEN or create {self.token_file}")
    
    def _refresh_token(self):
        """Refresh expired access token using refresh token"""
        refresh_token_file = Path(self.token_file).parent / ".whoop_refresh_token"
        
        if not refresh_token_file.exists():
            raise ValueError("No refresh token found. Please re-authorize via OAuth.")
        
        refresh_token = refresh_token_file.read_text().strip()
        
        # Refresh token endpoint
        data = {
            "grant_type": "refresh_token",
            "refresh_token": refresh_token
        }
        
        response = requests.post("https://api.prod.whoop.com/oauth/oauth2/token", data=data)
        
        if response.status_code == 200:
            token_data = response.json()
            new_access_token = token_data.get("access_token")
            new_refresh_token = token_data.get("refresh_token")
            
            # Save new tokens
            Path(self.token_file).write_text(new_access_token)
            if new_refresh_token:
                refresh_token_file.write_text(new_refresh_token)
            
            # Update current session token
            self.token = new_access_token
            self.headers["Authorization"] = f"Bearer {new_access_token}"
            
            print("✅ Access token auto-refreshed!", file=sys.stderr)
            return True
        else:
            raise ValueError(f"Token refresh failed: {response.status_code} - {response.text}")
    
    def _make_request(self, endpoint, params=None, retry_on_401=True):
        """Make GET request to Whoop API with automatic token refresh"""
        url = f"{self.BASE_URL}/{endpoint}"
        response = requests.get(url, headers=self.headers, params=params)
        
        if response.status_code == 401 and retry_on_401:
            # Token expired, try to refresh
            try:
                self._refresh_token()
                # Retry request with new token (but don't retry again to avoid infinite loop)
                return self._make_request(endpoint, params=params, retry_on_401=False)
            except Exception as e:
                raise ValueError(f"Token expired and refresh failed: {e}")
        
        response.raise_for_status()
        return response.json()
    
    def get_profile(self):
        """Get user profile information"""
        return self._make_request("user/profile/basic")
    
    def get_recovery(self, start_date=None, end_date=None, limit=7):
        """Get recovery data"""
        params = {"limit": limit}
        if start_date:
            params["start"] = start_date.isoformat()
        if end_date:
            params["end"] = end_date.isoformat()
        
        return self._make_request("recovery", params=params)
    
    def get_sleep(self, start_date=None, end_date=None, limit=7):
        """Get sleep data (v2 activity endpoint)"""
        params = {"limit": limit}
        if start_date:
            params["start"] = start_date.isoformat()
        if end_date:
            params["end"] = end_date.isoformat()
        
        return self._make_activity_request("sleep", params=params)
    
    def _make_activity_request(self, endpoint, params=None, retry_on_401=True):
        """Make GET request to activity endpoint with automatic token refresh"""
        url = f"{self.ACTIVITY_BASE_URL}/{endpoint}"
        response = requests.get(url, headers=self.headers, params=params)
        
        if response.status_code == 401 and retry_on_401:
            try:
                self._refresh_token()
                return self._make_activity_request(endpoint, params=params, retry_on_401=False)
            except Exception as e:
                raise ValueError(f"Token expired and refresh failed: {e}")
        
        response.raise_for_status()
        return response.json()
    
    def get_sleep_by_id(self, sleep_id):
        """Get specific sleep by ID"""
        return self._make_activity_request(f"sleep/{sleep_id}")
    
    def get_cycle(self, start_date=None, end_date=None, limit=7):
        """Get physiological cycle data (strain, calories, HR, HRV)"""
        params = {"limit": limit}
        if start_date:
            params["start"] = start_date.isoformat()
        if end_date:
            params["end"] = end_date.isoformat()
        
        return self._make_request("cycle", params=params)
    
    def get_cycle_by_id(self, cycle_id):
        """Get specific cycle by ID"""
        return self._make_request(f"cycle/{cycle_id}")
    
    def get_sleep_for_cycle(self, cycle_id):
        """Get sleep data for a specific cycle"""
        return self._make_request(f"cycle/{cycle_id}/sleep")
    
    def get_workout(self, start_date=None, end_date=None, limit=10):
        """Get workout data (v2 activity endpoint)"""
        params = {"limit": limit}
        if start_date:
            params["start"] = start_date.isoformat()
        if end_date:
            params["end"] = end_date.isoformat()
        
        return self._make_activity_request("workout", params=params)
    
    def get_workout_by_id(self, workout_id):
        """Get specific workout by ID"""
        return self._make_activity_request(f"workout/{workout_id}")
    
    def get_today_summary(self):
        """Get today's recovery, sleep (last night), and current cycle"""
        today = datetime.now().date()
        yesterday = today - timedelta(days=1)
        
        # Get today's recovery
        recovery = self.get_recovery(start_date=yesterday, end_date=today, limit=1)
        
        # Get last night's sleep
        sleep = self.get_sleep(start_date=yesterday, end_date=today, limit=1)
        
        # Get today's cycle (strain, HRV, etc.)
        cycle = self.get_cycle(start_date=yesterday, end_date=today, limit=1)
        
        return {
            "date": today.isoformat(),
            "recovery": recovery.get("records", [{}])[0] if recovery.get("records") else {},
            "sleep": sleep.get("records", [{}])[0] if sleep.get("records") else {},
            "cycle": cycle.get("records", [{}])[0] if cycle.get("records") else {}
        }


def main():
    parser = argparse.ArgumentParser(description="Whoop API client")
    parser.add_argument("--token-file", help="Path to file containing API token")
    parser.add_argument("--action", choices=["profile", "recovery", "sleep", "cycle", "workout", "today"], 
                       default="today", help="Action to perform")
    parser.add_argument("--days", type=int, default=7, help="Number of days of data to fetch")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    parser.add_argument("--id", help="ID for specific item lookup (cycle/sleep/workout)")
    
    args = parser.parse_args()
    
    try:
        client = WhoopClient(token_file=args.token_file)
        
        if args.action == "profile":
            data = client.get_profile()
        elif args.action == "recovery":
            data = client.get_recovery(limit=args.days)
        elif args.action == "sleep":
            if args.id:
                data = client.get_sleep_by_id(args.id)
            else:
                data = client.get_sleep(limit=args.days)
        elif args.action == "cycle":
            if args.id:
                data = client.get_cycle_by_id(int(args.id))
            else:
                data = client.get_cycle(limit=args.days)
        elif args.action == "workout":
            if args.id:
                data = client.get_workout_by_id(args.id)
            else:
                data = client.get_workout(limit=args.days)
        elif args.action == "today":
            data = client.get_today_summary()
        
        if args.json:
            print(json.dumps(data, indent=2))
        else:
            # Pretty print summary
            if args.action == "today":
                print_today_summary(data)
            else:
                print(json.dumps(data, indent=2))
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def print_today_summary(data):
    """Print human-readable today summary"""
    print(f"📊 Whoop Summary for {data['date']}")
    print("=" * 50)
    
    # Recovery
    recovery = data.get('recovery', {})
    if recovery:
        score = recovery.get('score', {})
        print(f"\n🔋 Recovery: {score.get('recovery_score', 'N/A')}%")
        print(f"   HRV: {score.get('hrv_rmssd_milli', 'N/A')} ms")
        print(f"   RHR: {score.get('resting_heart_rate', 'N/A')} bpm")
    
    # Sleep
    sleep = data.get('sleep', {})
    if sleep:
        score = sleep.get('score', {})
        duration_ms = sleep.get('score', {}).get('total_in_bed_time_milli', 0)
        hours = duration_ms / (1000 * 60 * 60) if duration_ms else 0
        print(f"\n😴 Sleep: {score.get('sleep_performance_percentage', 'N/A')}%")
        print(f"   Duration: {hours:.1f} hours")
        print(f"   Quality: {score.get('sleep_quality_percentage', 'N/A')}%")
    
    # Cycle (Strain)
    cycle = data.get('cycle', {})
    if cycle:
        score = cycle.get('score', {})
        print(f"\n💪 Strain: {score.get('strain', 'N/A')}")
        print(f"   Calories: {score.get('kilojoule', 0) / 4.184:.0f} kcal")


if __name__ == "__main__":
    main()
```

### scripts/whoop_oauth.py

```python
#!/usr/bin/env python3
"""
Whoop OAuth helper - generates auth URL and exchanges code for token

Usage:
  1. Create whoop-config.json with your app credentials:
     {
       "client_id": "your-client-id",
       "client_secret": "your-client-secret",
       "redirect_uri": "https://yourdomain.com/redirect.html"
     }
  
  2. Generate auth URL:
     python3 whoop_oauth.py --config whoop-config.json
  
  3. Authorize and get code from redirect page
  
  4. Exchange code for token:
     python3 whoop_oauth.py --config whoop-config.json exchange <CODE>
"""

import sys
import json
import argparse
import requests
from urllib.parse import urlencode
from pathlib import Path

AUTH_URL = "https://api.prod.whoop.com/oauth/oauth2/auth"
TOKEN_URL = "https://api.prod.whoop.com/oauth/oauth2/token"
DEFAULT_TOKEN_FILE = Path.home() / ".whoop_token"

def load_config(config_file):
    """Load OAuth config from JSON file"""
    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        required = ['client_id', 'client_secret', 'redirect_uri']
        missing = [k for k in required if k not in config]
        
        if missing:
            print(f"❌ Error: Missing required fields in config: {', '.join(missing)}")
            print("\nRequired format:")
            print(json.dumps({k: f"your-{k.replace('_', '-')}" for k in required}, indent=2))
            sys.exit(1)
        
        return config
    except FileNotFoundError:
        print(f"❌ Error: Config file not found: {config_file}")
        print("\nCreate a whoop-config.json file with:")
        print(json.dumps({
            "client_id": "your-client-id",
            "client_secret": "your-client-secret",
            "redirect_uri": "https://yourdomain.com/redirect.html"
        }, indent=2))
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Error: Invalid JSON in config file: {e}")
        sys.exit(1)

def generate_auth_url(config):
    """Generate authorization URL"""
    import secrets
    state = secrets.token_urlsafe(16)  # Generate random state for CSRF protection
    
    params = {
        "response_type": "code",
        "client_id": config['client_id'],
        "redirect_uri": config['redirect_uri'],
        "scope": "read:recovery read:sleep read:cycles read:workout read:profile",
        "state": state
    }
    
    url = f"{AUTH_URL}?{urlencode(params)}"
    
    print("=" * 70)
    print("🔗 STEP 1: AUTHORIZE YOUR APP")
    print("=" * 70)
    print("\nClick or copy this URL to your browser:")
    print(f"\n{url}\n")
    print(f"🔐 State (for verification): {state}")
    print("\n" + "=" * 70)
    print("📋 NEXT STEPS:")
    print("=" * 70)
    print("1. Click the link above")
    print("2. Log in to your Whoop account")
    print("3. Click 'Authorize' to grant access")
    print("4. You'll be redirected to your callback page")
    print("5. Copy the authorization CODE from the page")
    print("6. Run:")
    print(f"   python3 {sys.argv[0]} --config {sys.argv[2]} exchange <CODE>")
    print("=" * 70)

def exchange_code(config, code):
    """Exchange authorization code for access token"""
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "client_id": config['client_id'],
        "client_secret": config['client_secret'],
        "redirect_uri": config['redirect_uri']
    }
    
    print("🔄 Exchanging authorization code for access token...")
    
    try:
        response = requests.post(TOKEN_URL, data=data)
        
        if response.status_code == 200:
            token_data = response.json()
            access_token = token_data.get("access_token")
            refresh_token = token_data.get("refresh_token")
            expires_in = token_data.get("expires_in")
            
            print("\n" + "=" * 70)
            print("✅ SUCCESS! Access token received")
            print("=" * 70)
            print(f"\n🔑 Access Token:\n{access_token[:20]}...{access_token[-20:]}")
            
            if refresh_token:
                print(f"\n🔄 Refresh Token:\n{refresh_token[:20]}...{refresh_token[-20:]}")
            
            hours = expires_in // 3600 if expires_in else 0
            print(f"\n⏰ Token expires in: {expires_in} seconds (~{hours} hours)")
            
            # Save both access and refresh tokens
            DEFAULT_TOKEN_FILE.write_text(access_token)
            print(f"\n💾 Access token saved to: {DEFAULT_TOKEN_FILE}")
            
            if refresh_token:
                refresh_file = DEFAULT_TOKEN_FILE.parent / ".whoop_refresh_token"
                refresh_file.write_text(refresh_token)
                print(f"💾 Refresh token saved to: {refresh_file}")
                print("\n✨ Refresh token will auto-renew your access token when it expires!")
            print("\n" + "=" * 70)
            print("🎉 SETUP COMPLETE!")
            print("=" * 70)
            print("\nTest your connection:")
            print("  python3 scripts/whoop_client.py --action profile")
            print("=" * 70)
            
            return access_token
        else:
            print(f"\n❌ Error: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 400:
                print("\n💡 Troubleshooting:")
                print("- Make sure the authorization code hasn't expired (use it within a few minutes)")
                print("- Verify your client_id and client_secret are correct")
                print("- Check that redirect_uri matches exactly what you configured in Whoop")
            
            return None
    except requests.exceptions.RequestException as e:
        print(f"\n❌ Network error: {e}")
        return None

def refresh_access_token():
    """Refresh access token using saved refresh token"""
    refresh_token_file = DEFAULT_TOKEN_FILE.parent / ".whoop_refresh_token"
    
    if not refresh_token_file.exists():
        print("❌ No refresh token found. Run authorization first.")
        sys.exit(1)
    
    refresh_token = refresh_token_file.read_text().strip()
    
    data = {
        "grant_type": "refresh_token",
        "refresh_token": refresh_token
    }
    
    print("🔄 Refreshing access token...")
    response = requests.post(TOKEN_URL, data=data)
    
    if response.status_code == 200:
        token_data = response.json()
        new_access = token_data.get("access_token")
        new_refresh = token_data.get("refresh_token")
        
        DEFAULT_TOKEN_FILE.write_text(new_access)
        if new_refresh:
            refresh_token_file.write_text(new_refresh)
        
        print("\n✅ Token refreshed successfully!")
        print(f"💾 Saved to: {DEFAULT_TOKEN_FILE}")
    else:
        print(f"\n❌ Refresh failed: {response.status_code}")
        print(response.text)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Whoop OAuth helper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate authorization URL
  python3 whoop_oauth.py --config whoop-config.json
  
  # Exchange code for token
  python3 whoop_oauth.py --config whoop-config.json exchange <CODE>
  
  # Refresh expired token (no re-auth needed!)
  python3 whoop_oauth.py refresh

Config file format (whoop-config.json):
  {
    "client_id": "your-client-id-from-whoop",
    "client_secret": "your-client-secret-from-whoop",
    "redirect_uri": "https://yourdomain.com/redirect.html"
  }
        """
    )
    parser.add_argument('--config', help='Path to OAuth config JSON file')
    parser.add_argument('action', nargs='?', choices=['exchange', 'refresh'], help='Action to perform')
    parser.add_argument('code', nargs='?', help='Authorization code (for exchange action)')
    
    args = parser.parse_args()
    
    if args.action == 'refresh':
        refresh_access_token()
        return
    
    if not args.config:
        print("❌ Error: --config required (except for refresh action)")
        parser.print_help()
        sys.exit(1)
    
    config = load_config(args.config)
    
    if args.action == 'exchange':
        if not args.code:
            print("❌ Error: Authorization code required for exchange action")
            print(f"Usage: python3 {sys.argv[0]} --config {args.config} exchange <CODE>")
            sys.exit(1)
        exchange_code(config, args.code)
    else:
        # Generate auth URL
        generate_auth_url(config)

if __name__ == "__main__":
    main()
```

