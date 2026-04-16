---
name: google-news-api-skill
description: This skill automates the extraction of structured news data from Google News via BrowserAct API. Use this skill when the user asks for tasks such as: 1. Searching for news about a specific topic; 2. Tracking industry trends; 3. Monitoring public relations or sentiment; 4. Collecting competitor updates; 5. Getting the latest reports on specific keywords; 6. Monitoring brand exposure in media; 7. Researching market hot topics; 8. Summarizing daily industry news; 9. Tracking media activities of specific individuals; 10. Retrieving hot events from the past 24 hours; 11. Extracting structured data for market research; 12. Monitoring global breaking news.
---

# Google News Automation Skill

## 📖 Introduction
This skill provides a one-stop news collection service using BrowserAct's Google News API template. It extracts structured news results directly from Google News, including headlines, sources, publication times, and article links, providing clean and ready-to-use data without manual scraping.

## ✨ Features
1. **No Hallucinations**: Uses predefined workflows to ensure stable and accurate data extraction, avoiding AI-generated hallucinations.
2. **No CAPTCHA Issues**: Built-in mechanisms to bypass reCAPTCHA or other verification challenges automatically.
3. **No IP Restrictions**: Overcomes regional IP limitations and geofencing for stable global access.
4. **Fast Execution**: Executes tasks significantly faster than pure AI-driven browser automation.
5. **Cost-Effective**: Reduces data acquisition costs compared to token-heavy AI solutions.

## 🔑 API Key Guidance
Before running, check for the `BROWSERACT_API_KEY` environment variable. If it is not set, do not proceed with other actions. Instead, request and wait for the user to provide the key.
**Agent must inform the user**:
> "Since the BrowserAct API Key is not configured, please go to the [BrowserAct Console](https://www.browseract.com/reception/integrations) to get your Key and provide it to me here."

## 🛠️ Input Parameters Details
The Agent should configure the following parameters based on user needs when calling the script:

1. **Search_Keywords**
   - **Type**: `string`
   - **Description**: The keywords to search on Google News (e.g., company name, industry terms, competitor names).
   - **Example**: `Generative AI`, `Tesla`, `SpaceX`

2. **Publish_date**
   - **Type**: `string`
   - **Description**: Filters news based on publication time.
   - **Options**: 
     - `any time`: No time restriction.
     - `past hours`: Within the last few hours (best for breaking news).
     - `past 24 hours`: Within the last 24 hours (recommended for daily monitoring).
     - `past week`: Within the last week (short-term trend analysis).
     - `past year`: Within the last year (long-term research).
   - **Default**: `past week`

3. **Datelimit**
   - **Type**: `number`
   - **Description**: Maximum number of news items to extract in a single task.
   - **Default**: `30`
   - **Recommendation**: Use 10-30 for real-time monitoring; use larger values for deep research.

## 🚀 How to Call (Recommended)
The Agent should execute the following command to get results:

```bash
# Example call
python -u ./.cursor/skills/google-news-api-skill/scripts/google_news_api.py "search keywords" "time range" limit
```

### ⏳ Progress Monitoring
Since this task involves automated browser operations, it may take several minutes. The script will continuously output timestamped status logs (e.g., `[14:30:05] Task Status: running`).
**Agent Note**:
- Stay focused on the terminal output while waiting for the script.
- As long as new status logs are being printed, the task is running normally. Do not assume it is hung or unresponsive.
- Only consider retrying if the status remains unchanged for a long time or the script stops without returning results.

## 📊 Output Data Specification
Upon success, the script prints results parsed from the API response. Fields include:
- `headline`: Title of the news article.
- `source`: Publisher or news outlet.
- `news_link`: Resolved destination URL of the article.
- `published_time`: Timestamp displayed on Google News.
- `author`: Name of the author (if available).

## ⚠️ Error Handling & Retry Mechanism
If an error occurs (e.g., network issues or task failure), follow this logic:

1. **Check Output**:
   - If output contains `"Invalid authorization"`, the API Key is invalid. **Do not retry**. Guide the user to provide a correct API Key.
   - If output does not contain `"Invalid authorization"` but the task fails (e.g., output starts with `Error:` or result is empty), the Agent should **automatically retry once**.

2. **Retry Limit**:
   - Automatic retry is limited to **one** attempt. If it fails again, stop and report the error message to the user.

## 🌟 Typical Use Cases
1. **Industry Trend Tracking**: Find the latest developments in fields like "Low-altitude economy" or "Generative AI".
2. **PR Monitoring**: Monitor media exposure of a specific brand or company over the past 24 hours.
3. **Competitor Intelligence**: Collect information on new products or marketing activities from competitors over the past week.
4. **Market Research**: Get popular reports on specific keywords across different time dimensions.
5. **Individual Tracking**: Retrieve the latest news reports on industry leaders or public figures.
6. **Daily News Summary**: Automatically extract and summarize daily news in specific domains.
7. **Global Breaking News**: Get real-time updates on major global events.
8. **Structured Data Extraction**: Extract structured information like headlines, sources, and links for analysis.
9. **Media Exposure Analysis**: Evaluate the propagation heat of a project or event in mainstream news media.
10. **Long-term Research**: Retrieve all in-depth reports on a specific technical topic from the past year.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "phheng",
  "slug": "google-news-api-skill",
  "displayName": "Google News Api Skill",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770510747292,
    "commit": "https://github.com/openclaw/skills/commit/64b8e2fa3fa065ef50511a535622f8dbdc40ecb7"
  },
  "history": []
}
```

### scripts/google_news_api.py

```python
import os
import time
import requests
import json
import sys
import datetime
import io

# Force UTF-8 encoding for standard output and error streams to ensure compatibility with Windows PowerShell
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# API Configuration
# TEMPLATE_ID extracted from official BrowserAct Google News API documentation
TEMPLATE_ID = "77638424152140851"
API_BASE_URL = "https://api.browseract.com/v2/workflow"

def run_google_news_task(api_key, keywords, date_range="past week", limit=30):
    """
    Executes a Google News scraping task via BrowserAct API.
    
    Args:
        api_key (str): BrowserAct API Key
        keywords (str): Search keywords
        date_range (str): Time range filter (any time, past hours, past 24 hours, past week, past year)
        limit (int): Maximum number of items to extract
    """
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {
        "workflow_template_id": TEMPLATE_ID,
        "input_parameters": [
            {"name": "Search_Keywords", "value": keywords},
            {"name": "Publish_date", "value": date_range},
            {"name": "Datelimit", "value": str(limit)}
        ]
    }

    # 1. Start Task
    print(f"Starting task via BrowserAct API...", flush=True)
    try:
        response = requests.post(f"{API_BASE_URL}/run-task-by-template", json=payload, headers=headers)
        res = response.json()
    except Exception as e:
        print(f"Error: Connection to API failed - {e}", flush=True)
        return None

    if response.status_code == 401 or (isinstance(res, dict) and "Invalid authorization" in str(res)):
        print(f"Error: Invalid authorization. Please check your BrowserAct API Key.", flush=True)
        return None

    if "id" not in res:
        print(f"Error: Could not start task. Response: {res}", flush=True)
        return None
    
    task_id = res["id"]
    print(f"Task started successfully. Task ID: {task_id}", flush=True)
    
    # 2. Poll for Completion
    print(f"Waiting for task completion...", flush=True)
    while True:
        try:
            status_response = requests.get(f"{API_BASE_URL}/get-task-status?task_id={task_id}", headers=headers)
            status_res = status_response.json()
            status = status_res.get("status")
            
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] Task Status: {status}", flush=True)
            
            if status == "finished":
                print(f"[{timestamp}] Task finished successfully.", flush=True)
                break
            elif status in ["failed", "canceled"]:
                print(f"Error: Task {status}. Please check your BrowserAct dashboard.", flush=True)
                return None
        except Exception as e:
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] Polling error: {e}. Retrying in 10s...", flush=True)
            
        time.sleep(10)
    
    # 3. Get Results
    print(f"Retrieving results...", flush=True)
    try:
        task_info_response = requests.get(f"{API_BASE_URL}/get-task?task_id={task_id}", headers=headers)
        task_info = task_info_response.json()
        
        # Extract structured data from API response
        output = task_info.get("output", {})
        result_string = output.get("string")
        
        if result_string:
            return result_string
        else:
            return json.dumps(task_info, ensure_ascii=False)
    except Exception as e:
        print(f"Error: Failed to retrieve results - {e}", flush=True)
        return None

if __name__ == "__main__":
    # Get API Key from environment variable
    api_key = os.getenv("BROWSERACT_API_KEY")
    
    if len(sys.argv) < 2:
        print("Usage: python google_news_api.py <keywords> [date_range] [limit]", flush=True)
        print("Example: python google_news_api.py \"AI technology\" \"past 24 hours\" 10", flush=True)
        sys.exit(1)
        
    if not api_key:
        print("\n[!] ERROR: BrowserAct API Key is missing.", flush=True)
        print("Please follow these steps:", flush=True)
        print("1. Go to: https://www.browseract.com/reception/integrations", flush=True)
        print("2. Copy your API Key.", flush=True)
        print("3. Set it as an environment variable (BROWSERACT_API_KEY) or provide it in the chat.", flush=True)
        sys.exit(1)
        
    keywords = sys.argv[1]
    date_range = sys.argv[2] if len(sys.argv) > 2 else "past week"
    limit = sys.argv[3] if len(sys.argv) > 3 else 30
    
    result = run_google_news_task(api_key, keywords, date_range, limit)
    if result:
        # Final output for the Agent to process
        print(result, flush=True)
```

