# hotel-pricer Skill

A Go-based CLI for searching hotel availability and pricing using the Amadeus API.

## Description

This skill allows the agent to find hotel deals by city, check-in/out dates, and number of guests. It securely manages Amadeus API credentials and provides formatted JSON output.

## Prerequisites

- `go` (for installation)
- An Amadeus for Developers account with API Key and Secret.

## Installation

The `hotel-pricer` binary must be compiled and placed in the system's PATH.

```bash
# From the hotel-pricer source directory
go build
sudo mv hotel-pricer /usr/local/bin/
```

## Configuration

Credentials must be set before use.

```bash
hotel-pricer config set --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET
```

## Usage

### Search for Hotels

```bash
hotel-pricer search --city <IATA_CODE> --check-in <YYYY-MM-DD> --check-out <YYYY-MM-DD> [flags]
```

**Example:**
`hotel-pricer search --city NYC --check-in 2024-12-24 --check-out 2024-12-28 --guests 2`

### Flags

- `--city, -c`: City code (IATA) (required)
- `--check-in, -i`: Check-in date (YYYY-MM-DD) (required)
- `--check-out, -o`: Check-out date (YYYY-MM-DD) (required)
- `--guests, -g`: Number of guests (default: 1)
- `--radius, -r`: Search radius in kilometers (default: 20)

## [Additional Markdown]

### README.md

# hotel-pricer

`hotel-pricer` is a command-line interface (CLI) tool for searching hotel availability and pricing using the Amadeus Self-Service API. It is designed to be used both by humans and as a skill within the OpenClaw agent framework.

## Features

-   Search for hotels by city, dates, and number of guests.
-   Securely stores API credentials.
-   Implements token caching to reduce API calls.
-   Outputs clean, formatted JSON.

## Prerequisites

-   Go (v1.18+)
-   An [Amadeus for Developers](https://developers.amadeus.com/) account with an active API Key and API Secret.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/jrojas537/hotel-pricer.git
    cd hotel-pricer
    ```

2.  **Build the binary:**
    ```bash
    go build
    ```

3.  **Move the binary to your PATH:**
    ```bash
    sudo mv hotel-pricer /usr/local/bin/
    ```

## Configuration

Before you can use the tool, you must set your Amadeus API credentials:

```bash
hotel-pricer config set --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET
```

## Usage

To perform a search, use the `search` subcommand with the required flags.

```bash
hotel-pricer search --city <IATA_CODE> --check-in <YYYY-MM-DD> --check-out <YYYY-MM-DD> [flags]
```

### Example

```bash
hotel-pricer search --city NYC --check-in 2024-12-24 --check-out 2024-12-28 --guests 2
```

### All Flags

-   `--city, -c`: City code (IATA) to search for hotels (required).
-   `--check-in, -i`: Check-in date in YYYY-MM-DD format (required).
-   `--check-out, -o`: Check-out date in YYYY-MM-DD format (required).
-   `--guests, -g`: Number of guests (default: 1).
-   `--radius, -r`: Search radius in kilometers (default: 20).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jrojas537",
  "slug": "hotel-pricer",
  "displayName": "Hotel Pricer",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771293430329,
    "commit": "https://github.com/openclaw/skills/commit/9f27159b70a7e895ed6587b62bbf1b455ceed319"
  },
  "history": []
}
```

### amadeus/amadeus.go

```go
// Package amadeus handles interactions with the Amadeus Self-Service APIs.
package amadeus

import (
	"encoding/json"
	"fmt"
	"io/ioutil"
	"net/http"
	"net/url"
	"strings"
	"time"

	"github.com/spf13/viper"
)

const (
	// APIBaseURL is the base URL for the Amadeus test environment.
	APIBaseURL = "https://test.api.amadeus.com"
	// tokenURL is the endpoint for obtaining an OAuth2 access token.
	tokenURL = APIBaseURL + "/v1/security/oauth2/token"
)

// TokenResponse defines the structure of the JSON response from the Amadeus token endpoint.
type TokenResponse struct {
	AccessToken string `json:"access_token"`
	ExpiresIn   int    `json:"expires_in"`
}

// GetAmadeusToken performs the OAuth2 client credentials grant flow to obtain an access token.
// It implements a caching mechanism to reuse tokens until they expire.
func GetAmadeusToken(apiKey, apiSecret string) (string, error) {
	// 1. Check for an existing, non-expired token in the config.
	cachedToken := viper.GetString("amadeus.auth.token")
	tokenExpiryStr := viper.GetString("amadeus.auth.expiry")

	if cachedToken != "" && tokenExpiryStr != "" {
		tokenExpiry, err := time.Parse(time.RFC3339, tokenExpiryStr)
		// If the token is valid and expires more than 60 seconds in the future, reuse it.
		if err == nil && tokenExpiry.After(time.Now().Add(60*time.Second)) {
			return cachedToken, nil
		}
	}

	// 2. If no valid token is found, request a new one.
	fmt.Println("No valid token found, requesting a new one from Amadeus...")
	client := &http.Client{}

	// Prepare the request body.
	data := url.Values{}
	data.Set("grant_type", "client_credentials")
	data.Set("client_id", apiKey)
	data.Set("client_secret", apiSecret)

	// Create and execute the POST request.
	req, err := http.NewRequest("POST", tokenURL, strings.NewReader(data.Encode()))
	if err != nil {
		return "", fmt.Errorf("failed to create token request: %w", err)
	}
	req.Header.Add("Content-Type", "application/x-www-form-urlencoded")

	resp, err := client.Do(req)
	if err != nil {
		return "", fmt.Errorf("failed to execute token request: %w", err)
	}
	defer resp.Body.Close()

	body, err := ioutil.ReadAll(resp.Body)
	if err != nil {
		return "", fmt.Errorf("failed to read token response body: %w", err)
	}

	if resp.StatusCode != http.StatusOK {
		return "", fmt.Errorf("token request failed with status %d: %s", resp.StatusCode, string(body))
	}

	// Unmarshal the JSON response.
	var tokenResponse TokenResponse
	if err := json.Unmarshal(body, &tokenResponse); err != nil {
		return "", fmt.Errorf("failed to parse token response: %w", err)
	}

	// 3. Save the new token and its calculated expiry time to the config file.
	newExpiry := time.Now().Add(time.Duration(tokenResponse.ExpiresIn) * time.Second)
	viper.Set("amadeus.auth.token", tokenResponse.AccessToken)
	viper.Set("amadeus.auth.expiry", newExpiry.Format(time.RFC3339))

	if err := viper.WriteConfig(); err != nil {
		// Log the error but don't fail the operation, as we still have a valid token in memory.
		fmt.Printf("Warning: failed to write token to config file: %v\n", err)
	}

	return tokenResponse.AccessToken, nil
}
```

### cmd/config.go

```go
package cmd

import (
	"fmt"
	"os"
	"path/filepath"

	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

// configCmd represents the config command
var configCmd = &cobra.Command{
	Use:   "config",
	Short: "Manage API configuration",
	Long:  `Manage API configuration settings, such as API keys and secrets.`,
}

var setCmd = &cobra.Command{
	Use:   "set",
	Short: "Set a configuration value",
	Long:  `Set a configuration value, such as the API key or secret.`,
	Run: func(cmd *cobra.Command, args []string) {
		home, err := os.UserHomeDir()
		cobra.CheckErr(err)
		configPath := filepath.Join(home, ".config", "hotel-pricer")
		configFilePath := filepath.Join(configPath, "config.yaml")

		// Ensure the config directory exists
		if _, err := os.Stat(configPath); os.IsNotExist(err) {
			os.MkdirAll(configPath, 0755)
		}

		// Read existing config or create new
		viper.SetConfigFile(configFilePath)

		apiKey, _ := cmd.Flags().GetString("api-key")
		apiSecret, _ := cmd.Flags().GetString("api-secret")

		if apiKey != "" {
			viper.Set("amadeus.api_key", apiKey)
			fmt.Println("API Key has been set.")
		}

		if apiSecret != "" {
			viper.Set("amadeus.api_secret", apiSecret)
			fmt.Println("API Secret has been set.")
		}

		if err := viper.WriteConfigAs(configFilePath); err != nil {
			cobra.CheckErr(err)
		}
	},
}

func init() {
	rootCmd.AddCommand(configCmd)
	configCmd.AddCommand(setCmd)

	setCmd.Flags().String("api-key", "", "Amadeus API Key")
	setCmd.Flags().String("api-secret", "", "Amadeus API Secret")
}
```

### cmd/root.go

```go
package cmd

import (
	"fmt"
	"os"

	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

var cfgFile string

var rootCmd = &cobra.Command{
	Use:   "hotel-pricer",
	Short: "A CLI for finding hotel deals via the Amadeus API.",
	Long: `hotel-pricer is a command-line tool to search for hotel pricing and availability,
leveraging the Amadeus Self-Service APIs.`,
}

func Execute() {
	if err := rootCmd.Execute(); err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
}

func init() {
	cobra.OnInitialize(initConfig)
	rootCmd.PersistentFlags().StringVar(&cfgFile, "config", "", "config file (default is $HOME/.config/hotel-pricer/config.yaml)")
}

func initConfig() {
	if cfgFile != "" {
		viper.SetConfigFile(cfgFile)
	} else {
		home, err := os.UserHomeDir()
		cobra.CheckErr(err)
		configPath := home + "/.config/hotel-pricer"
		viper.AddConfigPath(configPath)
		viper.SetConfigName("config")
		viper.SetConfigType("yaml")
	}

	viper.AutomaticEnv()

	if err := viper.ReadInConfig(); err == nil {
		// fmt.Println("Using config file:", viper.ConfigFileUsed())
	}
}
```

### cmd/search.go

```go
package cmd

import (
	"encoding/json"
	"fmt"
	"io/ioutil"
	"net/http"

	"github.com/jrojas537/hotel-pricer/amadeus"
	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

// searchCmd represents the search command for finding hotel offers.
var searchCmd = &cobra.Command{
	Use:   "search",
	Short: "Search for hotel availability and pricing.",
	Long: `Search for hotel availability and pricing based on a city, check-in date, and check-out date.
Additional parameters like the number of guests and search radius can also be specified.`,
	Run: func(cmd *cobra.Command, args []string) {
		// --- 1. Get and Validate Flags ---
		city, _ := cmd.Flags().GetString("city")
		checkIn, _ := cmd.Flags().GetString("check-in")
		checkOut, _ := cmd.Flags().GetString("check-out")
		guests, _ := cmd.Flags().GetInt("guests")
		radius, _ := cmd.Flags().GetInt("radius")

		// Cobra's MarkFlagRequired handles the presence check, but we can keep this for safety.
		if city == "" || checkIn == "" || checkOut == "" {
			fmt.Println("Error: --city, --check-in, and --check-out flags are required.")
			return
		}

		// --- 2. Retrieve API Credentials ---
		apiKey := viper.GetString("amadeus.api_key")
		apiSecret := viper.GetString("amadeus.api_secret")

		if apiKey == "" || apiSecret == "" {
			fmt.Println("Error: API key and secret must be set. Use 'hotel-pricer config set --api-key <key> --api-secret <secret>'")
			return
		}

		// --- 3. Obtain OAuth2 Token ---
		fmt.Println("Authenticating with Amadeus...")
		token, err := amadeus.GetAmadeusToken(apiKey, apiSecret)
		if err != nil {
			fmt.Printf("Error getting access token: %v\n", err)
			return
		}

		// --- 4. Construct the API Request ---
		fmt.Println("Searching for hotel offers...")
		client := &http.Client{}
		searchURL := amadeus.APIBaseURL + "/v3/shopping/hotel-offers"
		req, err := http.NewRequest("GET", searchURL, nil)
		if err != nil {
			fmt.Printf("Error creating API request: %v\n", err)
			return
		}

		// Build and encode query parameters.
		q := req.URL.Query()
		q.Add("cityCode", city)
		q.Add("checkInDate", checkIn)
		q.Add("checkOutDate", checkOut)
		q.Add("adults", fmt.Sprintf("%d", guests))
		q.Add("radius", fmt.Sprintf("%d", radius))
		q.Add("radiusUnit", "KM")
		req.URL.RawQuery = q.Encode()

		// Set the Authorization header with the bearer token.
		req.Header.Add("Authorization", "Bearer "+token)

		// --- 5. Execute the Request ---
		resp, err := client.Do(req)
		if err != nil {
			fmt.Printf("Error executing API request: %v\n", err)
			return
		}
		defer resp.Body.Close()

		// --- 6. Read and Format the Response ---
		body, err := ioutil.ReadAll(resp.Body)
		if err != nil {
			fmt.Printf("Error reading API response body: %v\n", err)
			return
		}
		
		if resp.StatusCode != http.StatusOK {
			fmt.Printf("API request failed with status %d:\n", resp.StatusCode)
		}

		// Pretty print JSON response for readability.
		var prettyJSON map[string]interface{}
		if err := json.Unmarshal(body, &prettyJSON); err != nil {
			// If it's not valid JSON, just print the raw body.
			fmt.Println("Error parsing JSON response, showing raw output:")
			fmt.Println(string(body))
			return
		}

		pretty, err := json.MarshalIndent(prettyJSON, "", "  ")
		if err != nil {
			fmt.Printf("Error formatting JSON output: %v\n", err)
			return
		}

		fmt.Println(string(pretty))
	},
}

// init registers the search command and defines its flags.
func init() {
	rootCmd.AddCommand(searchCmd)

	// Define command-line flags for the search.
	searchCmd.Flags().StringP("city", "c", "", "City code (IATA) to search for hotels (e.g., 'NYC')")
	searchCmd.Flags().StringP("check-in", "i", "", "Check-in date (YYYY-MM-DD)")
	searchCmd.Flags().StringP("check-out", "o", "", "Check-out date (YYYY-MM-DD)")
	searchCmd.Flags().IntP("guests", "g", 1, "Number of guests")
	searchCmd.Flags().IntP("radius", "r", 20, "Search radius in kilometers")

	// Mark the essential flags as required.
	searchCmd.MarkFlagRequired("city")
	searchCmd.MarkFlagRequired("check-in")
	searchCmd.MarkFlagRequired("check-out")
}
```

### main.go

```go
package main

import "github.com/jrojas537/hotel-pricer/cmd"

func main() {
	cmd.Execute()
}
```

### package.json

```json
{
  "name": "@jrojas537/hotel-pricer",
  "version": "1.1.1",
  "description": "Search for hotel availability and pricing using the Amadeus API.",
  "author": "jrojas537@gmail.com"
}
```

