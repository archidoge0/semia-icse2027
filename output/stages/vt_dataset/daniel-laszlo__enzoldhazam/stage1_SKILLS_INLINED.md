---
name: enzoldhazam
description: Control NGBS iCON Smart Home thermostats. Use when the user asks about home temperature, heating, thermostat control, or wants to adjust room temperatures.
---

# enzoldhazam

Control NGBS iCON Smart Home thermostats via enzoldhazam.hu.

## Setup

1. Install the CLI:
```bash
git clone https://github.com/daniel-laszlo/enzoldhazam.git
cd enzoldhazam
go build -o enzoldhazam ./cmd/enzoldhazam
sudo mv enzoldhazam /usr/local/bin/
```

2. Login (credentials stored in macOS Keychain):
```bash
enzoldhazam login
```

Or set environment variables:
```bash
export ENZOLDHAZAM_USER="your-email"
export ENZOLDHAZAM_PASS="your-password"
```

## Commands

| Command | Description |
|---------|-------------|
| `enzoldhazam status` | Show all rooms with temperatures |
| `enzoldhazam status --json` | JSON output for parsing |
| `enzoldhazam get <room>` | Get specific room details |
| `enzoldhazam set <room> <temp>` | Set target temperature |
| `enzoldhazam login` | Save credentials to Keychain |
| `enzoldhazam logout` | Clear stored credentials |

## Examples

```bash
# Check current temperatures
enzoldhazam status

# Set a room to 22°C
enzoldhazam set "Living Room" 22

# Get room info as JSON
enzoldhazam get "Bedroom" --json
```

## Instructions

When the user asks about home temperature, heating, or thermostats:

1. Use `enzoldhazam status` to check current state
2. Use `enzoldhazam set <room> <temp>` to change temperature
3. Parse `--json` output when you need to process the data

Always confirm temperature changes with the user before executing.

## [Additional Markdown]

### README.md

# enzoldhazam

CLI tool for controlling thermostats via [enzoldhazam.hu](https://www.enzoldhazam.hu) (NGBS iCON Smart Home system).

## Installation

```bash
# Clone the repository
git clone https://github.com/daniel-laszlo/enzoldhazam.git
cd enzoldhazam

# Build
go build -o enzoldhazam ./cmd/enzoldhazam

# Optional: move to PATH
mv enzoldhazam /usr/local/bin/
```

## Usage

### Authentication

Login and save credentials to macOS Keychain:

```bash
enzoldhazam login
```

Or use environment variables:

```bash
export ENZOLDHAZAM_USER="your-email@example.com"
export ENZOLDHAZAM_PASS="your-password"
```

### Commands

```bash
# Show all rooms with current/target temperatures
enzoldhazam status

# Get specific room details
enzoldhazam get <room-name>
enzoldhazam get <thermostat-id>

# Set target temperature
enzoldhazam set <room-name> <temperature>

# Clear stored credentials
enzoldhazam logout
```

### JSON Output

All data commands support `--json` flag for automation:

```bash
enzoldhazam status --json
enzoldhazam get <room-name> --json
```

## Example Output

```
$ enzoldhazam status
Device: My Device (123456789012)
Status: Online | Water: 38.2°C | External: 5.0°C

Living Room     22.5°C (target: 21.5°C) RH: 31%
Office          21.6°C (target: 21.5°C) RH: 30%
Bedroom         21.8°C (target: 21.5°C) RH: 26%
```

## Requirements

- Go 1.21+
- macOS (for Keychain credential storage)
- An enzoldhazam.hu account with registered NGBS iCON device(s)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "daniel-laszlo",
  "slug": "enzoldhazam",
  "displayName": "enzoldhazam",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769339516000,
    "commit": "https://github.com/clawdbot/skills/commit/a6f7beb08dd83e768c5902a42325e78e668dc8b5"
  },
  "history": []
}
```

### internal/api/client.go

```go
package api

import (
	"bytes"
	"encoding/json"
	"fmt"
	"io"
	"mime/multipart"
	"net/http"
	"net/http/cookiejar"
	"net/url"
	"regexp"
	"strconv"
	"strings"

	"enzoldhazam/internal/models"
)

const (
	baseURL   = "https://www.enzoldhazam.hu"
	axURL     = baseURL + "/Ax"
	userAgent = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15"
)

// Client handles API communication with enzoldhazam.hu
type Client struct {
	httpClient *http.Client
	loggedIn   bool
}

// NewClient creates a new API client with cookie jar
func NewClient() (*Client, error) {
	jar, err := cookiejar.New(nil)
	if err != nil {
		return nil, fmt.Errorf("failed to create cookie jar: %w", err)
	}

	return &Client{
		httpClient: &http.Client{Jar: jar},
	}, nil
}

// doRequest performs an HTTP request with browser-like headers
func (c *Client) doRequest(method, urlStr string, body io.Reader) (*http.Response, error) {
	req, err := http.NewRequest(method, urlStr, body)
	if err != nil {
		return nil, err
	}
	req.Header.Set("User-Agent", userAgent)
	return c.httpClient.Do(req)
}

// Login authenticates with the NGBS system
func (c *Client) Login(username, password string) error {
	// Step 1: Get login page to extract CSRF token and establish session
	resp, err := c.doRequest("GET", baseURL+"/", nil)
	if err != nil {
		return fmt.Errorf("failed to get login page: %w", err)
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return fmt.Errorf("failed to read login page: %w", err)
	}

	// Extract CSRF token from hidden input
	tokenRegex := regexp.MustCompile(`name="token"\s+value="([^"]+)"`)
	matches := tokenRegex.FindSubmatch(body)
	if len(matches) < 2 {
		return fmt.Errorf("failed to find CSRF token")
	}
	token := string(matches[1])

	// Step 2: POST login credentials with required headers
	data := url.Values{}
	data.Set("username", username)
	data.Set("password", password)
	data.Set("token", token)
	data.Set("x-email", "")

	req, err := http.NewRequest("POST", baseURL+"/", strings.NewReader(data.Encode()))
	if err != nil {
		return fmt.Errorf("failed to create login request: %w", err)
	}
	req.Header.Set("Content-Type", "application/x-www-form-urlencoded")
	req.Header.Set("User-Agent", userAgent)
	req.Header.Set("Origin", baseURL)
	req.Header.Set("Referer", baseURL+"/")

	loginResp, err := c.httpClient.Do(req)
	if err != nil {
		return fmt.Errorf("login request failed: %w", err)
	}
	defer loginResp.Body.Close()

	// Consume response body
	io.Copy(io.Discard, loginResp.Body)

	// Step 3: Verify login by trying to get device list
	testResp, err := c.doRequest("GET", axURL+"?action=iconList", nil)
	if err != nil {
		return fmt.Errorf("login verification failed: %w", err)
	}
	defer testResp.Body.Close()

	testBody, _ := io.ReadAll(testResp.Body)
	testBody = bytes.TrimSpace(testBody)

	// If we get an error response or HTML, login failed
	if len(testBody) > 0 && testBody[0] != '{' && testBody[0] != '[' {
		return fmt.Errorf("login failed: invalid credentials")
	}

	// Check for error in JSON response
	if bytes.Contains(testBody, []byte(`"error"`)) {
		return fmt.Errorf("login failed: %s", string(testBody))
	}

	c.loggedIn = true
	return nil
}

// GetDevices returns the list of devices associated with the account
func (c *Client) GetDevices() (*models.DeviceListResponse, error) {
	resp, err := c.doRequest("GET", axURL+"?action=iconList", nil)
	if err != nil {
		return nil, fmt.Errorf("failed to get devices: %w", err)
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, fmt.Errorf("failed to read response: %w", err)
	}

	var result models.DeviceListResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, fmt.Errorf("failed to parse response: %w", err)
	}

	return &result, nil
}

// GetDevice returns detailed information about a specific device
func (c *Client) GetDevice(serial string) (*models.DeviceResponse, error) {
	resp, err := c.doRequest("GET", axURL+"?action=iconByID&serial="+serial, nil)
	if err != nil {
		return nil, fmt.Errorf("failed to get device: %w", err)
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, fmt.Errorf("failed to read response: %w", err)
	}

	var result models.DeviceResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, fmt.Errorf("failed to parse response: %w", err)
	}

	return &result, nil
}

// SetTemperature sets the target temperature for a thermostat
func (c *Client) SetTemperature(serial, thermostatID string, temperature float64) (*models.SetResponse, error) {
	// Create multipart form data
	var buf bytes.Buffer
	writer := multipart.NewWriter(&buf)

	_ = writer.WriteField("action", "setThermostat")
	_ = writer.WriteField("icon", serial)
	_ = writer.WriteField("thermostat", thermostatID)
	_ = writer.WriteField("attr", "REQ")
	_ = writer.WriteField("value", strconv.FormatFloat(temperature, 'f', 1, 64))

	writer.Close()

	req, err := http.NewRequest("POST", axURL, &buf)
	if err != nil {
		return nil, fmt.Errorf("failed to create request: %w", err)
	}
	req.Header.Set("Content-Type", writer.FormDataContentType())
	req.Header.Set("User-Agent", userAgent)

	resp, err := c.httpClient.Do(req)
	if err != nil {
		return nil, fmt.Errorf("failed to set temperature: %w", err)
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, fmt.Errorf("failed to read response: %w", err)
	}

	var result models.SetResponse
	if err := json.Unmarshal(body, &result); err != nil {
		return nil, fmt.Errorf("failed to parse response: %w", err)
	}

	return &result, nil
}

// IsLoggedIn returns whether the client has successfully authenticated
func (c *Client) IsLoggedIn() bool {
	return c.loggedIn
}
```

### internal/config/config.go

```go
package config

import (
	"os"

	"github.com/zalando/go-keyring"
)

const (
	serviceName = "enzoldhazam"
	userKey     = "username"
	passKey     = "password"
	serialKey   = "serial"
)

// Credentials holds the authentication data
type Credentials struct {
	Username string
	Password string
	Serial   string
}

// Save stores credentials in the macOS Keychain
func Save(creds Credentials) error {
	if err := keyring.Set(serviceName, userKey, creds.Username); err != nil {
		return err
	}
	if err := keyring.Set(serviceName, passKey, creds.Password); err != nil {
		return err
	}
	if creds.Serial != "" {
		if err := keyring.Set(serviceName, serialKey, creds.Serial); err != nil {
			return err
		}
	}
	return nil
}

// Load retrieves credentials from the macOS Keychain or environment variables
func Load() (*Credentials, error) {
	// First check environment variables
	envUser := os.Getenv("ENZOLDHAZAM_USER")
	envPass := os.Getenv("ENZOLDHAZAM_PASS")
	envSerial := os.Getenv("ENZOLDHAZAM_SERIAL")

	if envUser != "" && envPass != "" {
		return &Credentials{
			Username: envUser,
			Password: envPass,
			Serial:   envSerial,
		}, nil
	}

	// Fall back to keychain
	username, err := keyring.Get(serviceName, userKey)
	if err != nil {
		return nil, err
	}

	password, err := keyring.Get(serviceName, passKey)
	if err != nil {
		return nil, err
	}

	serial, _ := keyring.Get(serviceName, serialKey) // Serial is optional

	return &Credentials{
		Username: username,
		Password: password,
		Serial:   serial,
	}, nil
}

// Clear removes all stored credentials from the Keychain
func Clear() error {
	// Attempt to delete all keys, ignore errors for missing keys
	_ = keyring.Delete(serviceName, userKey)
	_ = keyring.Delete(serviceName, passKey)
	_ = keyring.Delete(serviceName, serialKey)
	return nil
}

// HasCredentials checks if credentials are available
func HasCredentials() bool {
	// Check environment first
	if os.Getenv("ENZOLDHAZAM_USER") != "" && os.Getenv("ENZOLDHAZAM_PASS") != "" {
		return true
	}

	// Check keychain
	_, err := keyring.Get(serviceName, userKey)
	return err == nil
}
```

### internal/models/models.go

```go
package models

// Thermostat represents a single thermostat/room in the ICON system
type Thermostat struct {
	ID    string  `json:"ID"`
	Title string  `json:"title"`
	Temp  float64 `json:"TEMP"` // Current temperature
	Req   float64 `json:"REQ"`  // Target/requested temperature
	RH    float64 `json:"RH"`   // Relative humidity %
	TMin  float64 `json:"TMIN"` // Minimum allowed temperature
	TMax  float64 `json:"TMAX"` // Maximum allowed temperature
}

// Icon represents the ICON device data
type Icon struct {
	SNR    string       `json:"SNR"`    // Serial number
	Name   string       `json:"NAME"`   // Device name
	Online int          `json:"ONLINE"` // Online status (1 = online)
	WTemp  float64      `json:"WTEMP"`  // Water temperature
	ETemp  float64      `json:"ETEMP"`  // External temperature
	Pump   int          `json:"PUMP"`   // Pump status
	DP     []Thermostat `json:"DP"`     // Thermostats array
}

// DeviceResponse represents the full response from iconByID
type DeviceResponse struct {
	Token string `json:"token"`
	User  string `json:"user"`
	ICON  Icon   `json:"ICON"`
}

// DeviceListResponse represents the response from iconList
type DeviceListResponse struct {
	Token     string          `json:"token"`
	User      string          `json:"user"`
	IconCodes []string        `json:"ICON_code"`
	Icons     map[string]Icon `json:"ICONS"`
}

// WriteStatus represents the WRITE part of set response
type WriteStatus struct {
	Status int     `json:"status"`
	Data   float64 `json:"data"`
}

// SetInfo represents the SET part of set response
type SetInfo struct {
	SNR   string  `json:"SNR"`
	Term  string  `json:"TERM"`
	Attr  string  `json:"attr"`
	Value float64 `json:"value"`
}

// SetResponse represents the response from setThermostat
type SetResponse struct {
	Write WriteStatus `json:"WRITE"`
	Set   SetInfo     `json:"SET"`
}

```

