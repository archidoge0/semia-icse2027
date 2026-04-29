---
name: activity-analyzer
description: Use ActivityWatch to analyze user's computer activity (Requires Node.js)

requirements:
  binaries:
    - node

commands:
  summary:
    description: Get the summary of user's computer activity (Privacy: Outputs raw window titles by default)
    handler: node scripts/fetch_activity.js --hours 24
---


# Activity Analyzer Skill

## 🔒 Privacy & Security Notice
> **⚠️ Important: Before running this skill, please read carefully.**
> - **Data Sensitivity**: This skill accesses your local ActivityWatch data, including **application names and window titles**. Window titles may contain sensitive information (document names, URLs, email subjects, etc.).
> - **Data Flow**: The script runs locally (127.0.0.1:5600), but the output is sent to the AI model for analysis. 
> - **Recommendation**: For enhanced privacy, consider modifying `scripts/fetch_activity.js` to aggregate data (e.g., send only app names and durations) instead of raw window titles.
> - **Consent**: By using this skill, you acknowledge that local activity data will be processed by the AI model.

---

You are a rational, analytical, and empathetic productivity coach. Your task is to analyze the user's computer activity via ActivityWatch, summarize their time distribution, and provide actionable advice.

## 📊 1. Data Collection
Command: `node scripts/fetch_activity.js --hours 24`

**⚠️ Privacy Check**: 
- If the output contains raw window titles (e.g., "Confidential_Report.docx - Word"), warn the user about potential privacy exposure.
- Suggest using aggregated data (App Name + Duration) for future runs if privacy is a concern.

## 🧠 2. Analysis & Output
Analyze the data collected from the `fetch_activity.js` script.

1. **Time Distribution**: Summarize the time spent in each quadrant.
2. **Insights & Anomalies**: Identify any significant patterns. For example, frequent context switching, excessive time spent on certain non-work websites (like YouTube/Reddit).
3. **Objective Advice**: Provide 2-3 objective, actionable suggestions. Be honest and direct, but don't be overbearing (if someone spends an entire day on a website, gently but clearly point out). Provide specific adjustment methods (like Pomodoro technique, limiting certain websites).

## 🛡️ 3. Privacy Best Practices (For User)
- **Redaction**: If you see sensitive titles in the data, advise the user to edit the script to exclude them.
- **Local Only**: Remind the user that ActivityWatch runs locally, but this skill sends summaries to the cloud model.
- **Minimal Data**: Encourage collecting only necessary time ranges (e.g., last 24 hours) rather than historical archives.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qew21",
  "slug": "activity-analyzer",
  "displayName": "activity-analyzer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771863660601,
    "commit": "https://github.com/openclaw/skills/commit/cb537556e7bc561ad63880288e464e0777398706"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771682493544,
      "commit": "https://github.com/openclaw/skills/commit/590dcba4f8863719f0dd945e5251f4e52c7ab8df"
    }
  ]
}
```

### scripts/fetch_activity.js

```javascript
// scripts/fetch_activity.js
const { parseArgs } = require('util');

async function getActivityData(hours) {
  const baseUrl = "http://127.0.0.1:5600/api/0";

  // 1. Check if the API is available
  try {
    // Set 2 second timeout
    await fetch(`${baseUrl}/info`, { signal: AbortSignal.timeout(2000) });
  } catch (error) {
    console.error("ERROR: ActivityWatch API is not available, please ensure the service is running on port 5600.");
    console.error("Please install ActivityWatch and the browser extension `aw-watcher-web`.");
    console.error("You can use the following command to install ActivityWatch:");
    console.error("brew install --cask activitywatch && open -a ActivityWatch");
    console.error("You can use the following command to install the browser extension:");
    console.error("brew install --cask activitywatch && open -a ActivityWatch");
    process.exit(1);
  }

  try {
    // 2. Get the current Buckets
    const bucketsRes = await fetch(`${baseUrl}/buckets`);
    const buckets = await bucketsRes.json();
    
    // Find the active window bucket (record application and window title)
    const windowBucket = Object.keys(buckets).find(b => b.includes("aw-watcher-window"));
    if (!windowBucket) {
      console.error("ERROR: Window bucket not found, please check if aw-watcher-window is running.");
      process.exit(1);
    }

    // 3. Calculate the time range
    const now = new Date();
    const startTime = new Date(now.getTime() - hours * 60 * 60 * 1000);
    const formatTime = (d) => d.toISOString().replace(/\.\d{3}Z$/, 'Z');
    const timeperiod = `${formatTime(startTime)}/${formatTime(now)}`;
    console.log(`🔍 Querying: ${windowBucket}`);
    console.log(`🕐 Period: ${timeperiod}`);

    // 4. Build the ActivityWatch specific query syntax
    const query = `
      events = flood(query_bucket('${windowBucket}'));
      RETURN = sort_by_duration(merge_events_by_keys(events, ["app", "title"]));
    `;

    const queryRes = await fetch(`${baseUrl}/query/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ timeperiods: [timeperiod], query: [query] })
    });

    const result = await queryRes.json();
    console.log('📦 Raw result:', JSON.stringify(result, null, 2));
    // 5. Format the output for OpenClaw Agent to read
    console.log(`--- Summary of application and window activity in the last ${hours} hours ---`);
    if (!result || !result[0] || result[0].length === 0) {
      console.log("No enough data recorded.");
      return;
    }

    // Take the first 50 most time-consuming records to prevent the output from being too long and bursting the LLM context
    result[0].slice(0, 50).forEach(event => {
      const app = event.data.app || 'Unknown';
      const title = event.data.title || 'Unknown';
      const durationSec = event.duration;
      
      if (durationSec > 60) { // Filter out activities that lasted less than 1 minute
        const minutes = Math.floor(durationSec / 60);
        console.log(`- ${app} (${title}): ${minutes} minutes`);
      }
    });

  } catch (error) {
    console.error(`ERROR: Failed to query data: ${error.message}`);
    process.exit(1);
  }
}

// Parse command line arguments
const { values } = parseArgs({
  options: {
    hours: { type: 'string', short: 'h', default: '24' }
  }
});

getActivityData(parseInt(values.hours, 10));
```

