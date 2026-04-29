---
name: "soccer-cli"
version: "1.0.0"
author: "J R"
description: "A CLI to check soccer scores, game details, and player stats from your terminal."
requires:
  bins:
    - name: "go"
      version: ">=1.18"
install: "install.sh"
usage: |
  soccer-cli scores "Manchester United"
  soccer-cli game <fixture_id>
  soccer-cli squad <fixture_id>
---

## soccer-cli

A command-line interface to check soccer scores, game details, and player stats using the API-Football service.

### Description

This skill provides a set of commands to quickly retrieve football data directly in your terminal. You can get the latest score for your favorite team, see detailed events from a specific match (like goals and cards), and view the full squad with player ratings and minutes played.

### Installation

1.  **Run the installer:**
    ```bash
    ./install.sh
    ```
    This will compile the Go program and move the `soccer-cli` binary to `~/.local/bin/`.

2.  **Configure API Key:**
    The CLI needs an API key from [API-Football](https://www.api-football.com/).

    Create a configuration file at `~/.config/soccer-cli/config.yaml`:
    ```bash
    mkdir -p ~/.config/soccer-cli
    touch ~/.config/soccer-cli/config.yaml
    ```

    Add your API key to the file in the following format:
    ```yaml
    apikey: YOUR_API_KEY_HERE
    ```

### Usage

-   **Get the latest score for a team:**
    ```bash
    soccer-cli scores "<team-name>"
    ```
    Example: `soccer-cli scores "Real Madrid"`

-   **Get detailed events from a game:**
    (Use the Fixture ID from the `scores` command)
    ```bash
    soccer-cli game <fixture_id>
    ```
    Example: `soccer-cli game 123456`

-   **Get the squad and player stats for a game:**
    ```bash
    soccer-cli squad <fixture_id>
    ```
    Example: `soccer-cli squad 123456`

## [Additional Markdown]

### README.md

# soccer-cli

A command-line interface to check soccer scores, game details, and player stats using the [API-Football](https://www.api-football.com/) service.

This tool is an OpenClaw skill that provides a set of commands to quickly retrieve football data directly in your terminal. You can get the latest score for your favorite team, see detailed events from a specific match (like goals and cards), and view the full squad with player ratings and minutes played.

## Installation

1.  **Prerequisites:**
    -   You must have **Go** (version 1.18 or higher) installed.
    -   Ensure `~/.local/bin` is in your shell's `PATH`.

2.  **Build and Install:**
    Clone this repository and run the installer:
    ```bash
    git clone https://github.com/jrojas537/soccer-cli.git
    cd soccer-cli
    chmod +x install.sh
    ./install.sh
    ```
    This will compile the program and move the `soccer-cli` binary to `~/.local/bin/`.

3.  **Configure API Key:**
    The CLI needs a free API key from [API-Football](https://www.api-football.com/).

    Create a configuration file at `~/.config/soccer-cli/config.yaml`:
    ```bash
    mkdir -p ~/.config/soccer-cli
    touch ~/.config/soccer-cli/config.yaml
    ```

    Add your API key to the file in the following format:
    ```yaml
    apikey: YOUR_API_KEY_HERE
    ```

## Usage

### Get the latest score for a team
This command returns the most recent match result and its Fixture ID.

```bash
soccer-cli scores "<team-name>"
```
**Example:**
```
$ soccer-cli scores "Manchester United"
+---------+------------+--------------------+---------+-----------+-----------+
|   ID    |    DATE    |        HOME        |  SCORE  |   AWAY    |  STATUS   |
+---------+------------+--------------------+---------+-----------+-----------+
| 1134599 | 2026-02-15 | Manchester United  | 2 - 1   | Liverpool | Match Finished |
+---------+------------+--------------------+---------+-----------+-----------+
```

### Get detailed events from a game
Using the Fixture ID from the `scores` command, you can get a log of goals, assists, and cards.

```bash
soccer-cli game <fixture_id>
```
**Example:**
```
$ soccer-cli game 1134599
```

### Get the squad and player stats for a game
Also using the Fixture ID, you can retrieve the full squad list with positions, minutes played, and individual player ratings.

```bash
soccer-cli squad <fixture_id>
```
**Example:**
```
$ soccer-cli squad 1134599
```

---
*Built as an OpenClaw skill.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jrojas537",
  "slug": "soccer-cli",
  "displayName": "Soccer Cli",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771329842918,
    "commit": "https://github.com/openclaw/skills/commit/2d1bc995c836fd76136094d45b240b457655d294"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771311743856,
      "commit": "https://github.com/openclaw/skills/commit/ea7bfc0aa81ec65547c43984f0f54edf9d87c2b6"
    }
  ]
}
```

### cmd/game.go

```go
package cmd

import (
	"fmt"
	"os"
	"strconv"

	"github.com/jrojas537/soccer-cli/pkg/api"
	"github.com/olekukonko/tablewriter"
	"github.com/spf13/cobra"
)

func init() {
	rootCmd.AddCommand(gameCmd)
}

var gameCmd = &cobra.Command{
	Use:   "game [fixture-id]",
	Short: "Get detailed events for a specific game.",
	Long:  `Retrieves and displays detailed events like goals, assists, and cards for a given fixture ID.`,
	Args:  cobra.ExactArgs(1),
	Run: func(cmd *cobra.Command, args []string) {
		fixtureID, err := strconv.Atoi(args[0])
		if err != nil {
			fmt.Println("Invalid fixture ID. It must be a number.")
			os.Exit(1)
		}

		client := api.NewClient(ApiKey)
		details, err := client.GetFixtureDetails(fixtureID)
		if err != nil {
			fmt.Printf("Error fetching game details: %v\n", err)
			os.Exit(1)
		}

		if len(details) == 0 {
			fmt.Println("No game found with that ID.")
			os.Exit(0)
		}

		fixture := details[0]
		fmt.Printf("Match: %s vs %s (%s)\n", fixture.Teams.Home.Name, fixture.Teams.Away.Name, fixture.League.Name)
		fmt.Printf("Score: %d - %d\n\n", fixture.Goals.Home, fixture.Goals.Away)

		// --- Goals Table ---
		goalTable := tablewriter.NewWriter(os.Stdout)
		goalTable.SetHeader([]string{"Minute", "Team", "Scorer", "Assist"})
		goalTable.SetCaption(true, "Goals")

		// --- Cards Table ---
		cardTable := tablewriter.NewWriter(os.Stdout)
		cardTable.SetHeader([]string{"Minute", "Team", "Player", "Card"})
		cardTable.SetCaption(true, "Cards")

		for _, event := range fixture.Events {
			minute := strconv.Itoa(event.Time.Elapsed) + "'"
			if event.Type == "Goal" {
				goalTable.Append([]string{minute, event.Team.Name, event.Player.Name, event.Assist.Name})
			}
			if event.Type == "Card" {
				cardTable.Append([]string{minute, event.Team.Name, event.Player.Name, event.Detail})
			}
		}

		if goalTable.NumLines() > 0 {
			goalTable.Render()
			fmt.Println()
		} else {
			fmt.Println("No goals scored in this match.")
		}

		if cardTable.NumLines() > 0 {
			cardTable.Render()
		} else {
			fmt.Println("No cards issued in this match.")
		}
	},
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
var ApiKey string

var rootCmd = &cobra.Command{
	Use:   "soccer-cli",
	Short: "A CLI to check soccer scores and game details.",
	Long: `soccer-cli is a command-line interface to interact with the API-Football
service, allowing you to retrieve scores, game details, and squad information
directly from your terminal.`,
}

func Execute() {
	if err := rootCmd.Execute(); err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
}

func init() {
	cobra.OnInitialize(initConfig)
	rootCmd.PersistentFlags().StringVar(&cfgFile, "config", "", "config file (default is $HOME/.config/soccer-cli/config.yaml)")
}

func initConfig() {
	if cfgFile != "" {
		viper.SetConfigFile(cfgFile)
	} else {
		home, err := os.UserHomeDir()
		cobra.CheckErr(err)
		configPath := home + "/.config/soccer-cli"
		viper.AddConfigPath(configPath)
		viper.SetConfigName("config")
		viper.SetConfigType("yaml")
	}

	viper.AutomaticEnv()

	if err := viper.ReadInConfig(); err != nil {
		if _, ok := err.(viper.ConfigFileNotFoundError); ok {
			fmt.Println("Config file not found. Please create one at ~/.config/soccer-cli/config.yaml")
			fmt.Println("Example:\napikey: YOUR_API_KEY_HERE")
			os.Exit(1)
		} else {
			fmt.Printf("Error reading config file: %s\n", err)
			os.Exit(1)
		}
	}

	ApiKey = viper.GetString("apikey")
	if ApiKey == "" {
		fmt.Println("API key is missing from the config file.")
		os.Exit(1)
	}
}
```

### cmd/scores.go

```go
package cmd

import (
	"fmt"
	"os"
	"strconv"
	"time"

	"github.com/jrojas537/soccer-cli/pkg/api"
	"github.com/olekukonko/tablewriter"
	"github.com/spf13/cobra"
)

func init() {
	rootCmd.AddCommand(scoresCmd)
}

var scoresCmd = &cobra.Command{
	Use:   "scores [team-name]",
	Short: "Get the latest score for a specific team.",
	Long:  `Retrieves and displays the most recent match result for a given football team.`,
	Args:  cobra.ExactArgs(1),
	Run: func(cmd *cobra.Command, args []string) {
		teamName := args[0]
		client := api.NewClient(ApiKey)

		teams, err := client.GetTeam(teamName)
		if err != nil {
			fmt.Printf("Error fetching team: %v\n", err)
			os.Exit(1)
		}

		if len(teams) == 0 {
			fmt.Printf("No team found matching '%s'\n", teamName)
			os.Exit(1)
		}
		
		// For simplicity, we'll use the first match
		teamID := teams[0].Team.ID
		fixtures, err := client.GetLatestFixturesForTeam(teamID, 1)
		if err != nil {
			fmt.Printf("Error fetching fixtures: %v\n", err)
			os.Exit(1)
		}

		if len(fixtures) == 0 {
			fmt.Println("No recent fixtures found for this team.")
			os.Exit(0)
		}

		fixture := fixtures[0]

		table := tablewriter.NewWriter(os.Stdout)
		table.SetHeader([]string{"ID", "Date", "Home", "Score", "Away", "Status"})
		
		score := fmt.Sprintf("%d - %d", fixture.Goals.Home, fixture.Goals.Away)
		date := time.Unix(int64(fixture.Fixture.Timestamp), 0).Format("2006-01-02")

		table.Append([]string{
			strconv.Itoa(fixture.Fixture.ID),
			date,
			fixture.Teams.Home.Name,
			score,
			fixture.Teams.Away.Name,
			fixture.Fixture.Status.Long,
		})
		
		table.Render()
	},
}
```

### cmd/squad.go

```go
package cmd

import (
	"fmt"
	"os"
	"strconv"

	"github.com/jrojas537/soccer-cli/pkg/api"
	"github.com/olekukonko/tablewriter"
	"github.com/spf13/cobra"
)

func init() {
	rootCmd.AddCommand(squadCmd)
}

var squadCmd = &cobra.Command{
	Use:   "squad [fixture-id]",
	Short: "Get the squad, ratings, and minutes played for a specific game.",
	Long:  `Retrieves and displays the starting lineup, player ratings, and minutes played for a given fixture ID.`,
	Args:  cobra.ExactArgs(1),
	Run: func(cmd *cobra.Command, args []string) {
		fixtureID, err := strconv.Atoi(args[0])
		if err != nil {
			fmt.Println("Invalid fixture ID. It must be a number.")
			os.Exit(1)
		}

		client := api.NewClient(ApiKey)
		teamStats, err := client.GetPlayerStatsForFixture(fixtureID)
		if err != nil {
			fmt.Printf("Error fetching player stats: %v\n", err)
			os.Exit(1)
		}

		if len(teamStats) < 2 { // Expecting two teams
			fmt.Println("Could not retrieve full squad data for this match. The game may not have happened yet or data is unavailable.")
			os.Exit(0)
		}
		
		homeTeam := teamStats[0]
		awayTeam := teamStats[1]

		// --- Home Team Table ---
		fmt.Printf("\n--- %s ---\n", homeTeam.Team.Name)
		homeTable := tablewriter.NewWriter(os.Stdout)
		homeTable.SetHeader([]string{"Player", "Position", "Minutes", "Rating"})
		for _, playerDetail := range homeTeam.Players {
			stats := playerDetail.Statistics[0] // Assuming one set of stats per player per game
			if stats.Games.Minutes > 0 { 
				homeTable.Append([]string{
					playerDetail.Player.Name,
					stats.Games.Position,
					strconv.Itoa(stats.Games.Minutes),
					stats.Games.Rating,
				})
			}
		}
		homeTable.Render()

		// --- Away Team Table ---
		fmt.Printf("\n--- %s ---\n", awayTeam.Team.Name)
		awayTable := tablewriter.NewWriter(os.Stdout)
		awayTable.SetHeader([]string{"Player", "Position", "Minutes", "Rating"})
		for _, playerDetail := range awayTeam.Players {
			stats := playerDetail.Statistics[0]
			if stats.Games.Minutes > 0 {
				awayTable.Append([]string{
					playerDetail.Player.Name,
					stats.Games.Position,
					strconv.Itoa(stats.Games.Minutes),
					stats.Games.Rating,
				})
			}
		}
		awayTable.Render()
	},
}
```

### install.sh

```shell
#!/bin/bash
# install.sh

# This script builds and installs the soccer-cli binary.

# Exit immediately if a command exits with a non-zero status.
set -e

echo "Building soccer-cli..."

# Build the Go binary. This creates a 'soccer-cli' executable in the current directory.
go build -o soccer-cli main.go

# Define the installation directory.
# We'll use ~/.local/bin, which is a common place for user-installed executables.
# Make sure to add this directory to your shell's PATH if it isn't already.
INSTALL_DIR="$HOME/.local/bin"

# Create the installation directory if it doesn't exist.
mkdir -p "$INSTALL_DIR"

# Move the binary to the installation directory.
mv soccer-cli "$INSTALL_DIR/"

echo "soccer-cli installed successfully to $INSTALL_DIR"
echo "Please ensure '$INSTALL_DIR' is in your PATH."
```

### main.go

```go
package main

import "github.com/jrojas537/soccer-cli/cmd"

func main() {
	cmd.Execute()
}
```

### pkg/api/client.go

```go
package api

import (
	"encoding/json"
	"fmt"
	"net/http"
	"time"
)

const BaseURL = "https://v3.football.api-sports.io"

type Client struct {
	ApiKey     string
	HttpClient *http.Client
}

func NewClient(apiKey string) *Client {
	return &Client{
		ApiKey:     apiKey,
		HttpClient: &http.Client{Timeout: 10 * time.Second},
	}
}

func (c *Client) sendRequest(endpoint string, target interface{}) error {
	req, err := http.NewRequest("GET", fmt.Sprintf("%s%s", BaseURL, endpoint), nil)
	if err != nil {
		return err
	}

	req.Header.Set("x-apisports-key", c.ApiKey)
	req.Header.Set("Content-Type", "application/json")

	res, err := c.HttpClient.Do(req)
	if err != nil {
		return err
	}
	defer res.Body.Close()

	if res.StatusCode != http.StatusOK {
		return fmt.Errorf("API request failed with status: %s", res.Status)
	}
	
	// Use a generic wrapper to decode the top-level structure
	var apiResp APIResponse
	apiResp.Response = target // Point the generic response field to our specific target struct
	
	return json.NewDecoder(res.Body).Decode(&apiResp)
}

func (c *Client) GetTeam(teamName string) ([]TeamResponse, error) {
	var teams []TeamResponse
	endpoint := fmt.Sprintf("/teams?search=%s", teamName)
	err := c.sendRequest(endpoint, &teams)
	return teams, err
}

func (c *Client) GetLatestFixturesForTeam(teamID int, limit int) ([]FixtureResponse, error) {
	var fixtures []FixtureResponse
	endpoint := fmt.Sprintf("/fixtures?team=%d&last=%d", teamID, limit)
	err := c.sendRequest(endpoint, &fixtures)
	return fixtures, err
}

func (c *Client) GetFixtureDetails(fixtureID int) ([]FixtureResponse, error) {
	var fixtureDetails []FixtureResponse
	endpoint := fmt.Sprintf("/fixtures?id=%d", fixtureID)
	err := c.sendRequest(endpoint, &fixtureDetails)
	return fixtureDetails, err
}

func (c *Client) GetPlayerStatsForFixture(fixtureID int) ([]PlayerStatsParent, error) {
	var playerStats []PlayerStatsParent
	endpoint := fmt.Sprintf("/fixtures/players?fixture=%d", fixtureID)
	err := c.sendRequest(endpoint, &playerStats)
	return playerStats, err
}
```

### pkg/api/models.go

```go
package api

// --- Team Search ---
type TeamResponse struct {
	Team Team `json:"team"`
}

type Team struct {
	ID   int    `json:"id"`
	Name string `json:"name"`
}

// --- Fixture (Game) ---
type FixtureResponse struct {
	Fixture  Fixture   `json:"fixture"`
	League   League    `json:"league"`
	Teams    Teams     `json:"teams"`
	Goals    Goals     `json:"goals"`
	Events   []Event   `json:"events"`
	Lineups  []Lineup  `json:"lineups"`
	Players  []PlayerInfo `json:"players"`
}

type Fixture struct {
	ID        int    `json:"id"`
	Date      string `json:"date"`
	Timestamp int    `json:"timestamp"`
	Status    Status `json:"status"`
}

type Status struct {
	Long    string `json:"long"`
	Short   string `json:"short"`
	Elapsed int    `json:"elapsed"`
}

type League struct {
	Name    string `json:"name"`
	Round   string `json:"round"`
}

type Teams struct {
	Home Team `json:"home"`
	Away Team `json:"away"`
}

type Goals struct {
	Home int `json:"home"`
	Away int `json:"away"`
}

// --- Events ---
type Event struct {
	Time   Time   `json:"time"`
	Team   Team   `json:"team"`
	Player Player `json:"player"`
	Assist Player `json:"assist"`
	Type   string `json:"type"` // Goal, Card
	Detail string `json:"detail"` // e.g., "Normal Goal", "Yellow Card", "Red Card"
}

type Time struct {
	Elapsed int `json:"elapsed"`
}

type Player struct {
	ID   int    `json:"id"`
	Name string `json:"name"`
}

// --- Lineups/Squads ---
type Lineup struct {
	Team    Team     `json:"team"`
	Coach   Player   `json:"coach"`
	Formation string `json:"formation"`
	StartXI   []PlayerInfo `json:"startXI"`
	Substitutes []PlayerInfo `json:"substitutes"`
}

type PlayerInfo struct {
	Player Player `json:"player"`
}

// --- Player Stats ---
// This is a separate response structure for the /fixtures/players endpoint
type PlayerStatsParent struct {
	Team    Team     `json:"team"`
	Players []PlayerStatistics `json:"players"`
}

type PlayerStatistics struct {
	Player     Player      `json:"player"`
	Statistics []Statistic `json:"statistics"`
}

type Statistic struct {
	Games  Games  `json:"games"`
}

type Games struct {
	Minutes  int    `json:"minutes"`
	Position string `json:"position"`
	Rating   string `json:"rating"`
}


// --- Generic API Response Wrappers ---
type APIResponse struct {
	Get        string        `json:"get"`
	Parameters interface{}   `json:"parameters"`
	Errors     []interface{} `json:"errors"`
	Results    int           `json:"results"`
	Paging     Paging        `json:"paging"`
	Response   interface{}   `json:"response"`
}
```

