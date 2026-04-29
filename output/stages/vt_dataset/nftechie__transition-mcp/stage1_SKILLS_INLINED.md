---
name: transition-mcp
description: AI-powered multisport coaching — get personalized workouts, training plans, and performance analytics for running, cycling, swimming, and triathlon.
homepage: https://www.transition.fun
---

# Multisport Coach API

AI coach that creates personalized training plans for runners, cyclists, swimmers, and triathletes. This skill provides access to workout plans, performance metrics, AI coaching, and plan adaptation. Powered by [Transition](https://www.transition.fun).

## Authentication

Authenticated endpoints require the `TRANSITION_API_KEY` environment variable. Pass it as the `X-API-Key` header on every request. If it's not set, tell the user to generate one in the Transition app under Settings > API Keys.

**Base URL:** `https://api.transition.fun`

## Free Endpoint (No Auth Required)

### Workout of the Day

Generate a random structured workout. Each request returns a different workout.

```bash
curl "https://api.transition.fun/api/v1/wod?sport=run&duration=45"
```

**Parameters:**
- `sport` — `run`, `bike`, `swim`, or `strength` (default: `run`)
- `duration` — minutes, 10-300 (default: `45`)

**Response:**
```json
{
  "date": "2026-02-09",
  "sport": "run",
  "name": "Tempo Builder",
  "description": "Build aerobic endurance with sustained tempo efforts",
  "duration_minutes": 45,
  "intensity": "moderate",
  "segments": [
    {"name": "Warm-up", "duration_minutes": 9, "intensity": "easy", "description": "Easy jog to warm up"},
    {"name": "Tempo", "duration_minutes": 27, "intensity": "moderate", "description": "Steady tempo at comfortably hard pace"},
    {"name": "Cool-down", "duration_minutes": 9, "intensity": "easy", "description": "Easy jog to cool down"}
  ]
}
```

## Authenticated Endpoints

### Get Workouts

Retrieve scheduled workouts for a date range.

```bash
curl -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/workouts?start=2026-02-09&end=2026-02-15"
```

**Parameters:**
- `start` — Start date (YYYY-MM-DD, required)
- `end` — End date (YYYY-MM-DD, required)
- Maximum range between `start` and `end` is 90 days.

### Get Workout Details

```bash
curl -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/workouts/123"
```

### Generate Workouts

Trigger AI workout generation for the user's training plan.

```bash
curl -X POST -H "X-API-Key: $TRANSITION_API_KEY" \
  -H "Content-Type: application/json" \
  "https://api.transition.fun/api/v1/workouts/generate"
```

### Adapt Workouts

Adapt the training plan based on recent performance or schedule changes.

```bash
curl -X POST -H "X-API-Key: $TRANSITION_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"reason": "feeling fatigued after race weekend"}' \
  "https://api.transition.fun/api/v1/workouts/adapt"
```

### Check Generation Status

Poll whether workout generation/adaptation is complete.

```bash
curl -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/workouts/status"
```

### Performance Management Chart (PMC)

Get CTL (fitness), ATL (fatigue), and TSB (form) data.

```bash
curl -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/performance/pmc"
```

### Performance Stats

Get FTP, threshold paces, heart rate zones, and other metrics.

```bash
curl -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/performance/stats"
```

### AI Coach Chat

Chat with the AI endurance coach. Returns a streaming response (SSE).

```bash
curl -X POST -H "X-API-Key: $TRANSITION_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "Should I do intervals today or rest?"}' \
  "https://api.transition.fun/api/v1/coach/chat"
```

### Chat History

```bash
curl -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/coach/history"
```

### Athlete Profile

```bash
curl -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/profile"
```

### Push Workout to Garmin

```bash
curl -X POST -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/workouts/123/push-garmin"
```

## Rate Limits

| Tier | Read Endpoints | AI Endpoints |
|------|---------------|-------------|
| Free | 100/day | 3/day |
| Paid | 10,000/day | 100/day |

**Read endpoints:** workouts, metrics, profile, history
**AI endpoints:** coach chat, adapt, generate

Rate limit errors return HTTP 429 with a message indicating which limit was exceeded.

## Tips for Agents

1. **Check fatigue before recommending hard workouts.** Call `GET /api/v1/performance/pmc` and look at TSB (Training Stress Balance). If TSB is below -20, the athlete is likely fatigued — suggest easier workouts or rest.

2. **Use adapt sparingly.** Plan adaptation regenerates the entire training plan using AI. Only trigger it when the athlete explicitly asks for changes or when there's a significant reason (injury, schedule change, race date change).

3. **Use the free WOD endpoint for casual users.** If someone just wants a quick workout without signing up, use `GET /api/v1/wod`. No API key needed.

4. **Workout generation is async.** After calling `POST /workouts/generate` or `POST /workouts/adapt`, poll `GET /workouts/status` until it returns ready, then fetch the workouts.

5. **Date format is always YYYY-MM-DD** for all date parameters.

## [Additional Markdown]

### README.md

# Transition MCP

AI-powered coaching for runners, cyclists, swimmers, and triathletes. Get personalized workouts, training plan adaptation, performance analytics, and AI coaching — all accessible from Claude, MCP clients, or any HTTP client.

Powered by **[Transition](https://www.transition.fun)**

## Quick Start

Try it right now — no API key needed:

```bash
curl "https://api.transition.fun/api/v1/wod?sport=run&duration=45"
```

For personalized features (your training plan, performance data, AI coach), you need a Transition account + API key. See [Getting an API Key](#getting-an-api-key) below.

---

## Three Ways to Use This

### 1. Claude Code / OpenClaw Skill (Recommended)

The simplest option. Claude reads the skill file and calls the API directly — no binary, no MCP protocol, just HTTP. Also available on [OpenClaw](https://openclaw.com).

```bash
# Clone into your skills directory
git clone https://github.com/nftechie/transition-mcp.git ~/.claude/skills/transition-mcp
```

Set your API key:

```bash
# Add to your shell profile (~/.zshrc, ~/.bashrc, etc.)
export TRANSITION_API_KEY="tr_live_xxxxxxxxxxxxxxxxxxxxx"
```

Now in Claude Code, you can say things like:
- "What's my workout today?"
- "Show me my fitness trend for the last month"
- "Ask my coach if I should do intervals or rest today"
- "Generate me a 30-minute swim workout"

Claude reads `SKILL.md` and knows how to call every endpoint.

### 2. MCP Server (Claude Desktop, Cursor, etc.)

For MCP-compatible clients. The server wraps the Transition API as MCP tools and resources.

**Install:**

```bash
cd mcp
go build -o transition-mcp .
```

**Configure Claude Desktop** (`~/Library/Application Support/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "transition-mcp": {
      "command": "/absolute/path/to/transition-mcp",
      "env": {
        "TRANSITION_API_KEY": "tr_live_xxxxxxxxxxxxxxxxxxxxx"
      }
    }
  }
}
```

Restart Claude Desktop. You'll see 6 tools and 3 resources available:

**Tools:**
| Tool | Description |
|------|-------------|
| `get_todays_workout` | Today's scheduled workout |
| `get_week_plan` | 7-day training plan |
| `adapt_plan` | Trigger plan adaptation |
| `get_fitness_metrics` | CTL/ATL/TSB performance data |
| `chat_with_coach` | AI endurance coach |
| `generate_workout` | Free Workout of the Day (no auth) |

**Resources:**
| Resource | Description |
|----------|-------------|
| `transition://athlete/profile` | Goals, experience, preferences |
| `transition://athlete/recent-activities` | Last 14 days of workouts |
| `transition://athlete/performance` | FTP, thresholds, PMC data |

### 3. Direct API

Use the API from scripts, automations, or any HTTP client. See [SKILL.md](SKILL.md) for complete endpoint documentation with curl examples.

```bash
# Get this week's workouts
curl -H "X-API-Key: $TRANSITION_API_KEY" \
  "https://api.transition.fun/api/v1/workouts?start=2026-02-09&end=2026-02-15"

# Ask the AI coach a question
curl -X POST -H "X-API-Key: $TRANSITION_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "My left knee hurts after long runs. Should I adjust my plan?"}' \
  "https://api.transition.fun/api/v1/coach/chat"
```

---

## Getting an API Key

1. Download [Transition](https://www.transition.fun) (iOS/Android)
2. Create an account and complete onboarding
3. Go to **Settings > API Keys**
4. Tap **Generate New Key** — you'll see a key starting with `tr_live_`
5. Copy it immediately (it's only shown once)

Free tier includes 100 read requests/day and 3 AI requests/day. Plenty for personal use.

## Rate Limits

| Tier | Read Endpoints | AI Endpoints |
|------|---------------|-------------|
| Free | 100/day | 3/day |
| Paid | 10,000/day | 100/day |

**Read:** workouts, metrics, profile, history | **AI:** coach chat, adapt, generate

---

## Examples

See the [`examples/`](examples/) directory for scripts:
- `curl-examples.sh` — All endpoints with curl
- More coming soon

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nftechie",
  "slug": "transition-mcp",
  "displayName": "Transition MCP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770672835373,
    "commit": "https://github.com/openclaw/skills/commit/54fc0302ba653f4f543469e6b13d461591018050"
  },
  "history": []
}
```

### examples/curl-examples.sh

```shell
#!/usr/bin/env bash
# Transition API — curl examples
# Requires: TRANSITION_API_KEY environment variable (for authenticated endpoints)

set -euo pipefail

BASE="https://api.transition.fun"
KEY="${TRANSITION_API_KEY:-}"

# ─── Free (no auth) ──────────────────────────────────────────────────────────

echo "=== Workout of the Day (no auth required) ==="
curl -s "$BASE/api/v1/wod?sport=run&duration=45" | jq .

echo ""
echo "=== Swim WOD, 30 minutes ==="
curl -s "$BASE/api/v1/wod?sport=swim&duration=30" | jq .

# ─── Authenticated ───────────────────────────────────────────────────────────

if [ -z "$KEY" ]; then
  echo ""
  echo "Set TRANSITION_API_KEY to run authenticated examples."
  echo "  export TRANSITION_API_KEY=tr_live_xxxxxxxxxxxxxxxxxxxxx"
  exit 0
fi

echo ""
echo "=== This Week's Workouts ==="
START=$(date +%Y-%m-%d)
END=$(date -v+6d +%Y-%m-%d 2>/dev/null || date -d "+6 days" +%Y-%m-%d)
curl -s -H "X-API-Key: $KEY" "$BASE/api/v1/workouts?start=$START&end=$END" | jq .

echo ""
echo "=== Performance Stats ==="
curl -s -H "X-API-Key: $KEY" "$BASE/api/v1/performance/stats" | jq .

echo ""
echo "=== PMC (Fitness/Fatigue/Form) ==="
curl -s -H "X-API-Key: $KEY" "$BASE/api/v1/performance/pmc" | jq .

echo ""
echo "=== Athlete Profile ==="
curl -s -H "X-API-Key: $KEY" "$BASE/api/v1/profile" | jq .

echo ""
echo "=== AI Coach Chat ==="
curl -s -X POST -H "X-API-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "What should I focus on this week?"}' \
  "$BASE/api/v1/coach/chat"

echo ""
echo "=== Chat History ==="
curl -s -H "X-API-Key: $KEY" "$BASE/api/v1/coach/history" | jq .
```

### mcp/client.go

```go
package main

import (
	"bufio"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"strings"
	"time"
)

// TransitionClient wraps the Transition public API
type TransitionClient struct {
	baseURL    string
	apiKey     string
	httpClient *http.Client
}

// NewTransitionClient creates a new API client
func NewTransitionClient(baseURL, apiKey string) *TransitionClient {
	return &TransitionClient{
		baseURL: strings.TrimRight(baseURL, "/"),
		apiKey:  apiKey,
		httpClient: &http.Client{
			Timeout: 60 * time.Second,
		},
	}
}

func (tc *TransitionClient) doRequest(method, path string, body io.Reader) (*http.Response, error) {
	url := tc.baseURL + path
	req, err := http.NewRequest(method, url, body)
	if err != nil {
		return nil, err
	}

	if tc.apiKey != "" {
		req.Header.Set("X-API-Key", tc.apiKey)
	}
	req.Header.Set("Content-Type", "application/json")
	req.Header.Set("Accept", "application/json")

	return tc.httpClient.Do(req)
}

// Get performs a GET request and returns the JSON response as a string
func (tc *TransitionClient) Get(path string) (string, error) {
	resp, err := tc.doRequest("GET", path, nil)
	if err != nil {
		return "", fmt.Errorf("request failed: %w", err)
	}
	defer resp.Body.Close()

	data, err := io.ReadAll(resp.Body)
	if err != nil {
		return "", fmt.Errorf("failed to read response: %w", err)
	}

	if resp.StatusCode >= 400 {
		return "", fmt.Errorf("API error %d: %s", resp.StatusCode, string(data))
	}

	return string(data), nil
}

// Post performs a POST request and returns the JSON response as a string
func (tc *TransitionClient) Post(path string, body interface{}) (string, error) {
	var reader io.Reader
	if body != nil {
		jsonData, err := json.Marshal(body)
		if err != nil {
			return "", fmt.Errorf("failed to marshal body: %w", err)
		}
		reader = strings.NewReader(string(jsonData))
	}

	resp, err := tc.doRequest("POST", path, reader)
	if err != nil {
		return "", fmt.Errorf("request failed: %w", err)
	}
	defer resp.Body.Close()

	data, err := io.ReadAll(resp.Body)
	if err != nil {
		return "", fmt.Errorf("failed to read response: %w", err)
	}

	if resp.StatusCode >= 400 {
		return "", fmt.Errorf("API error %d: %s", resp.StatusCode, string(data))
	}

	return string(data), nil
}

// PostSSE performs a POST request that returns a Server-Sent Events stream,
// collects all data chunks, and returns the concatenated text
func (tc *TransitionClient) PostSSE(path string, body interface{}) (string, error) {
	var reader io.Reader
	if body != nil {
		jsonData, err := json.Marshal(body)
		if err != nil {
			return "", fmt.Errorf("failed to marshal body: %w", err)
		}
		reader = strings.NewReader(string(jsonData))
	}

	resp, err := tc.doRequest("POST", path, reader)
	if err != nil {
		return "", fmt.Errorf("request failed: %w", err)
	}
	defer resp.Body.Close()

	if resp.StatusCode >= 400 {
		data, _ := io.ReadAll(resp.Body)
		return "", fmt.Errorf("API error %d: %s", resp.StatusCode, string(data))
	}

	// Check if this is actually an SSE response
	contentType := resp.Header.Get("Content-Type")
	if !strings.Contains(contentType, "text/event-stream") {
		// Not SSE, just read the whole body
		data, err := io.ReadAll(resp.Body)
		if err != nil {
			return "", fmt.Errorf("failed to read response: %w", err)
		}
		return string(data), nil
	}

	// Parse SSE stream
	var result strings.Builder
	scanner := bufio.NewScanner(resp.Body)
	for scanner.Scan() {
		line := scanner.Text()
		if strings.HasPrefix(line, "data: ") {
			chunk := strings.TrimPrefix(line, "data: ")
			if chunk == "[DONE]" {
				break
			}
			result.WriteString(chunk)
		}
	}

	return result.String(), scanner.Err()
}
```

### mcp/main.go

```go
package main

import (
	"context"
	"log"
	"os"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

func main() {
	apiKey := os.Getenv("TRANSITION_API_KEY")
	baseURL := os.Getenv("TRANSITION_API_URL")
	if baseURL == "" {
		baseURL = "https://api.transition.fun"
	}

	client := NewTransitionClient(baseURL, apiKey)

	server := mcp.NewServer(&mcp.Implementation{
		Name:    "transition-mcp",
		Version: "1.0.0",
	}, nil)

	registerTools(server, client)
	registerResources(server, client)

	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

### mcp/resources.go

```go
package main

import (
	"context"
	"fmt"
	"time"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

func registerResources(s *mcp.Server, client *TransitionClient) {
	// transition://athlete/profile
	s.AddResource(&mcp.Resource{
		URI:         "transition://athlete/profile",
		Name:        "Athlete Profile",
		Description: "Goals, experience level, training preferences, and equipment",
		MIMEType:    "application/json",
	}, func(ctx context.Context, req *mcp.ReadResourceRequest) (*mcp.ReadResourceResult, error) {
		data, err := client.Get("/api/v1/profile")
		if err != nil {
			return nil, fmt.Errorf("failed to get profile: %w", err)
		}
		return &mcp.ReadResourceResult{
			Contents: []*mcp.ResourceContents{{
				URI:  "transition://athlete/profile",
				Text: data,
			}},
		}, nil
	})

	// transition://athlete/recent-activities
	s.AddResource(&mcp.Resource{
		URI:         "transition://athlete/recent-activities",
		Name:        "Recent Activities",
		Description: "Workouts and matched activities from the last 14 days",
		MIMEType:    "application/json",
	}, func(ctx context.Context, req *mcp.ReadResourceRequest) (*mcp.ReadResourceResult, error) {
		end := time.Now().Format("2006-01-02")
		start := time.Now().AddDate(0, 0, -13).Format("2006-01-02")
		data, err := client.Get(fmt.Sprintf("/api/v1/workouts?start=%s&end=%s", start, end))
		if err != nil {
			return nil, fmt.Errorf("failed to get recent activities: %w", err)
		}
		return &mcp.ReadResourceResult{
			Contents: []*mcp.ResourceContents{{
				URI:  "transition://athlete/recent-activities",
				Text: data,
			}},
		}, nil
	})

	// transition://athlete/performance
	s.AddResource(&mcp.Resource{
		URI:         "transition://athlete/performance",
		Name:        "Performance Data",
		Description: "FTP, threshold paces, heart rate zones, and PMC (CTL/ATL/TSB) data",
		MIMEType:    "application/json",
	}, func(ctx context.Context, req *mcp.ReadResourceRequest) (*mcp.ReadResourceResult, error) {
		stats, err := client.Get("/api/v1/performance/stats")
		if err != nil {
			return nil, fmt.Errorf("failed to get performance stats: %w", err)
		}
		pmc, err := client.Get("/api/v1/performance/pmc")
		if err != nil {
			return nil, fmt.Errorf("failed to get PMC data: %w", err)
		}
		combined := fmt.Sprintf(`{"stats":%s,"pmc":%s}`, stats, pmc)
		return &mcp.ReadResourceResult{
			Contents: []*mcp.ResourceContents{{
				URI:  "transition://athlete/performance",
				Text: combined,
			}},
		}, nil
	})
}
```

### mcp/tools.go

```go
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"time"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

// parseArgs unmarshals the raw JSON arguments into a map
func parseArgs(raw json.RawMessage) map[string]interface{} {
	var args map[string]interface{}
	if len(raw) > 0 {
		json.Unmarshal(raw, &args)
	}
	if args == nil {
		args = map[string]interface{}{}
	}
	return args
}

func registerTools(s *mcp.Server, client *TransitionClient) {
	// get_todays_workout - Get today's scheduled workout
	s.AddTool(&mcp.Tool{
		Name:        "get_todays_workout",
		Description: "Get today's scheduled workout from your training plan",
	}, func(ctx context.Context, req *mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		today := time.Now().Format("2006-01-02")
		data, err := client.Get(fmt.Sprintf("/api/v1/workouts?start=%s&end=%s", today, today))
		if err != nil {
			return errorResult(fmt.Sprintf("Failed to get today's workout: %v", err)), nil
		}
		return textResult(data), nil
	})

	// get_week_plan - Get 7-day training plan
	s.AddTool(&mcp.Tool{
		Name:        "get_week_plan",
		Description: "Get your training plan for the next 7 days",
	}, func(ctx context.Context, req *mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		start := time.Now().Format("2006-01-02")
		end := time.Now().AddDate(0, 0, 6).Format("2006-01-02")
		data, err := client.Get(fmt.Sprintf("/api/v1/workouts?start=%s&end=%s", start, end))
		if err != nil {
			return errorResult(fmt.Sprintf("Failed to get week plan: %v", err)), nil
		}
		return textResult(data), nil
	})

	// adapt_plan - Trigger plan adaptation
	s.AddTool(&mcp.Tool{
		Name:        "adapt_plan",
		Description: "Adapt your training plan based on recent performance, fatigue, or schedule changes. Use sparingly — only when the athlete explicitly wants plan changes.",
	}, func(ctx context.Context, req *mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		args := parseArgs(req.Params.Arguments)
		body := map[string]interface{}{}
		if reason, ok := args["reason"].(string); ok {
			body["reason"] = reason
		}
		data, err := client.Post("/api/v1/workouts/adapt", body)
		if err != nil {
			return errorResult(fmt.Sprintf("Failed to adapt plan: %v", err)), nil
		}
		return textResult(data), nil
	})

	// get_fitness_metrics - Get CTL/ATL/TSB data
	s.AddTool(&mcp.Tool{
		Name:        "get_fitness_metrics",
		Description: "Get Performance Management Chart (PMC) data: CTL (fitness), ATL (fatigue), TSB (form). Check this before recommending hard workouts — if TSB is very negative, the athlete may need rest.",
	}, func(ctx context.Context, req *mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		data, err := client.Get("/api/v1/performance/pmc")
		if err != nil {
			return errorResult(fmt.Sprintf("Failed to get fitness metrics: %v", err)), nil
		}
		return textResult(data), nil
	})

	// chat_with_coach - AI coaching conversation
	s.AddTool(&mcp.Tool{
		Name:        "chat_with_coach",
		Description: "Chat with the AI endurance coach. Useful for training advice, workout explanations, race strategy, and nutrition guidance.",
	}, func(ctx context.Context, req *mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		args := parseArgs(req.Params.Arguments)
		message, ok := args["message"].(string)
		if !ok || message == "" {
			return errorResult("message is required"), nil
		}
		body := map[string]interface{}{
			"message": message,
		}
		data, err := client.PostSSE("/api/v1/coach/chat", body)
		if err != nil {
			return errorResult(fmt.Sprintf("Failed to chat with coach: %v", err)), nil
		}
		return textResult(data), nil
	})

	// generate_workout - Free WOD (no auth needed)
	s.AddTool(&mcp.Tool{
		Name:        "generate_workout",
		Description: "Generate a Workout of the Day. Free, no API key needed. Good for quick standalone workouts.",
	}, func(ctx context.Context, req *mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		args := parseArgs(req.Params.Arguments)
		sport := "run"
		duration := 45

		if s, ok := args["sport"].(string); ok {
			sport = s
		}
		if d, ok := args["duration"].(float64); ok {
			duration = int(d)
		}

		data, err := client.Get(fmt.Sprintf("/api/v1/wod?sport=%s&duration=%d", sport, duration))
		if err != nil {
			return errorResult(fmt.Sprintf("Failed to generate workout: %v", err)), nil
		}
		return textResult(data), nil
	})
}

func textResult(text string) *mcp.CallToolResult {
	return &mcp.CallToolResult{
		Content: []mcp.Content{
			&mcp.TextContent{Text: text},
		},
	}
}

func errorResult(msg string) *mcp.CallToolResult {
	return &mcp.CallToolResult{
		Content: []mcp.Content{
			&mcp.TextContent{Text: msg},
		},
		IsError: true,
	}
}
```

