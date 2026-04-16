---
name: discogs-cli
description: An OpenClaw skill to manage a user's vinyl record collection on Discogs.
metadata: {"clawdbot":{"emoji":"Vinyl","requires":{"bins":["go"]}}}
---

# Discogs Collection Manager Skill for OpenClaw

This skill provides a command-line interface to interact with a user's record collection on Discogs.com. It is designed specifically for use within the OpenClaw assistant and uses a subcommand structure similar to `git` or `gog`.

## Prerequisites

This skill is a Go program and requires the Go toolchain to be installed.

**Installation (Debian/Ubuntu):**
`sudo apt-get update && sudo apt-get install -y golang-go`

## One-Time Setup

Before first use, you must run the included installer script. This will compile the Go binary and place it in a predictable location within the skill's directory.

1.  **Run the installer:**
    ```bash
    skills/discogs-cli/install.sh
    ```

2.  **Configure Credentials:**
    This command saves your Discogs token and username to a configuration file (`~/.config/discogs-cli/config.yaml`).
    ```bash
    skills/discogs-cli/bin/discogs-cli config set -u "YourUsername" -t "YourSecretToken"
    ```

## Usage

All commands must be prefixed with the full path to the binary.

### Fetch Album Art

Downloads the album art for a given release and displays it in the chat.

```bash
skills/discogs-cli/bin/discogs-cli release art <release_id>
```

### List Collection Folders

Shows all folders and their record counts.

```bash
skills/discogs-cli/bin/discogs-cli collection list-folders
```

### List Releases in a Folder

Shows all records within a specific folder. The output is a formatted table.

```bash
# List all releases from the "All" folder (default)
skills/discogs-cli/bin/discogs-cli collection list

# List all releases from a specific folder by ID
skills/discogs-cli/bin/discogs-cli collection list --folder 8815833
```

## Search the Discogs Database

Search for releases, artists, or labels.

```bash
# Search for a release (default type)
skills/discogs-cli/bin/discogs-cli search "Daft Punk - Discovery"

# Search for an artist
skills/discogs-cli/bin/discogs-cli search --type artist "Aphex Twin"
```

## Manage Your Wantlist

Work with your Discogs wantlist.

### List Your Wantlist

Displays all items in your wantlist.

```bash
skills/discogs-cli/bin/discogs-cli wantlist list
```

### Add to Your Wantlist

Adds a release to your wantlist by its ID.

```bash
skills/discogs-cli/bin/discogs-cli wantlist add 12345
```

### Remove from Your Wantlist

Removes a release from your wantlist by its ID.

```bash
skills/discogs-cli/bin/discogs-cli wantlist remove 12345
```

## Caching and Valuation Commands

These commands rely on a local cache for performance. You must run `sync` first to populate the cache.

### Sync Collection Details (Slow)

Fetches detailed data for every item in the collection and builds a local cache. This command is slow and should be run in the background. Inform the user that this will take time.

```bash
skills/discogs-cli/bin/discogs-cli collection sync
```

### Get Collection Value (Fast)

Reads the local cache to provide the estimated market value for each item and the total collection. This command is fast. If it fails, the cache is likely missing, and you need to run the `sync` command.

```bash
skills/discogs-cli/bin/discogs-cli collection value
```

### Get Single Release Details (Fast)

Provides a detailed view of a single release, including tracklist.

```bash
skills/discogs-cli/bin/discogs-cli collection get 35198584
```

## [Additional Markdown]

### README.md

# discogs-cli

A command-line interface for managing your vinyl record collection on Discogs. This tool is built with Go and is designed to be a skill for the OpenClaw AI assistant, but it can also be used as a standalone CLI.

## A Note From The Author

This is one of my first projects building a skill from scratch, and I'm new to both Go and the OpenClaw skill ecosystem. I'm actively learning and will continue to work on this project, improving it with new features and better code as I go. My goal is to add more functionality, such as adding/removing records and implementing pagination for large collections.

---

## Features

*   **List Collection Folders:** View all the folders in your Discogs collection.
*   **List Releases:** Get a clean, tabular view of all the records within a specific folder.
*   **Fetch Album Art:** Download and display the cover art for any release.
*   **Search Database:** Search for artists, releases, and labels on Discogs.
*   **Manage Wantlist:** List, add, or remove items from your wantlist.
*   **Secure Configuration:** Your Discogs username and personal access token are stored securely in a local configuration file.

## Getting Started

Follow these instructions to get the tool compiled and configured on your local machine.

### Prerequisites

You must have the Go programming language toolchain installed.

*   **Debian/Ubuntu:** `sudo apt-get update && sudo apt-get install -y golang-go`
*   For other systems, follow the official installation instructions at [go.dev](https://go.dev/doc/install).

### Installation & Configuration

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/jrojas537/discogs-cli.git
    cd discogs-cli
    ```

2.  **Build the Binary:**
    This command compiles the Go source code into an executable binary.
    ```bash
    cd ./scripts && go build -o discogs-cli . && cd ..
    ```
    This will create a `discogs-cli` executable inside the `./scripts/` directory.

3.  **Set Your Credentials:**
    Run the `config set` command to securely save your Discogs username and a Personal Access Token.
    ```bash
    ./scripts/discogs-cli config set -u "YourDiscogsUsername" -t "YourDiscogsToken"
    ```
    *You can generate a Personal Access Token from your Discogs account settings.*

4.  **Making it Globally Accessible (Optional):**
    To run `discogs-cli` from anywhere without typing the full path, you need to place the executable in a directory that is in your system's PATH.

    -   **Option A: Move the binary (Recommended)**
        Move the compiled `discogs-cli` binary to a standard location like `/usr/local/bin`.
        ```bash
        sudo mv ./scripts/discogs-cli /usr/local/bin/discogs-cli
        ```

    -   **Option B: Create a Symbolic Link**
        Alternatively, you can create a symbolic link from its current location to a directory in your PATH.
        ```bash
        sudo ln -s "$(pwd)/scripts/discogs-cli" /usr/local/bin/discogs-cli
        ```

    Once you've done this, you can run the tool from any directory by simply typing `discogs-cli`.

## Usage

If you've made the binary globally accessible, you can run the following commands from anywhere. Otherwise, you will need to use the full path to the executable (e.g., `./scripts/discogs-cli`).

### Release Commands
```bash
# Download and display the album art for a specific release
discogs-cli release art 4570366
```

### Collection Commands
```bash
# List all collection folders
discogs-cli collection list-folders

# List records from the default "All" folder
discogs-cli collection list

# List records from a specific folder using its ID
discogs-cli collection list --folder 1234567
```

### Search Commands
```bash
# Search for a release (default type)
discogs-cli search "Daft Punk - Discovery"

# Search for an artist
discogs-cli search --type artist "Aphex Twin"
```

### Wantlist Commands

Manage your Discogs wantlist.
```bash
# Display all items in your wantlist
discogs-cli wantlist list

# Add a release to your wantlist by its ID
discogs-cli wantlist add 12345

# Remove a release from your wantlist by its ID
discogs-cli wantlist remove 12345
```

## Advanced Features (Caching & Valuation)

This tool includes a local caching mechanism to provide advanced features like collection valuation without constantly hitting the Discogs API.

### `collection sync`

This is the most important new command. It fetches detailed information (including lowest price) for every single item in your collection and saves it to a local cache file.

**This command will be slow**, especially on the first run, as it needs to make an API request for every album you own. It will show a progress bar.

```bash
discogs-cli collection sync
```
You should run this command periodically (e.g., once a week) to keep your local price data up to date.

### `collection value`

This command reads the data from the cache created by `sync` and provides a table of the lowest market price for each album. It also calculates a total estimated value for the entire collection. This command is always fast as it uses local data.

```bash
discogs-cli collection value
```
If the cache is missing, it will prompt you to run `discogs-cli collection sync`.

### `collection get <RELEASE_ID>`

This command provides a detailed "card" of information for a single release, including the tracklist. It is the best way to see deep details for one album.

```bash
discogs-cli collection get 35198584
```


## License

This project is licensed under the MIT License.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jrojas537",
  "slug": "discogs-cli",
  "displayName": "Discogs Cli",
  "latest": {
    "version": "1.3.1",
    "publishedAt": 1771293413514,
    "commit": "https://github.com/openclaw/skills/commit/9fc37b45e86b5ab408ffe2c3ff661bfbddee950f"
  },
  "history": [
    {
      "version": "1.2.1",
      "publishedAt": 1771215560108,
      "commit": "https://github.com/openclaw/skills/commit/478956d35994751b357fb0c214aff43b220b64ab"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1771207606442,
      "commit": "https://github.com/openclaw/skills/commit/1f13f6f59b2e34ebf7beceff14d600ad8272b276"
    }
  ]
}
```

### discogs/client.go

```go
// Package discogs provides a client for interacting with the Discogs API.
package discogs

import (
	"encoding/json"
	"fmt"
	"io/ioutil"
	"log"
	"net/http"

	"github.com/irlndts/go-discogs"
	"github.com/spf13/viper"
)

// --- Custom Client for Wantlist ---

// Client manages requests to the Discogs API, including the wantlist.
type Client struct {
	LegacyClient discogs.Discogs // For existing collection/search calls
	HTTPClient   *http.Client
	Token        string
}

// NewClient creates a new configured Discogs API client.
func NewClient() *Client {
	token := viper.GetString("token")
	username := viper.GetString("username")

	if token == "" || username == "" {
		log.Fatalf("Error: 'token' and 'username' not set in config file.")
	}

	legacyClient, err := discogs.New(&discogs.Options{
		UserAgent: "OpenClawDiscogsSkill/1.3",
		Token:     token,
	})
	if err != nil {
		log.Fatalf("Error creating Discogs legacy client: %v", err)
	}

	return &Client{
		LegacyClient: legacyClient,
		HTTPClient:   &http.Client{},
		Token:        token,
	}
}

// WantlistRequest performs a raw HTTP request to a given Discogs API endpoint.
// It is used for wantlist operations not covered by the legacy client.
func (c *Client) WantlistRequest(method, url string, target interface{}) error {
	req, err := http.NewRequest(method, url, nil)
	if err != nil {
		return fmt.Errorf("failed to create request: %w", err)
	}

	// Set the required headers for authentication and user-agent.
	req.Header.Set("User-Agent", "OpenClawDiscogsSkill/1.3")
	req.Header.Set("Authorization", fmt.Sprintf("Discogs token=%s", c.Token))

	resp, err := c.HTTPClient.Do(req)
	if err != nil {
		return fmt.Errorf("failed to execute request: %w", err)
	}
	defer resp.Body.Close()

	// Check for non-successful status codes.
	if resp.StatusCode >= 300 {
		return fmt.Errorf("API request failed with status: %s", resp.Status)
	}

	// If a target struct is provided, unmarshal the response body into it.
	if target != nil {
		body, err := ioutil.ReadAll(resp.Body)
		if err != nil {
			return fmt.Errorf("failed to read response body: %w", err)
		}
		if err := json.Unmarshal(body, target); err != nil {
			return fmt.Errorf("failed to unmarshal response: %w", err)
		}
	}

	return nil
}


// --- API Response Types ---

type Artist struct {
	Name string `json:"name"`
}

type Image struct {
	Type        string `json:"type"`
	URI         string `json:"uri"`
	ResourceURL string `json:"resource_url"`
	URI150      string `json:"uri150"`
	Width       int    `json:"width"`
	Height      int    `json:"height"`
}

type Release struct {
	Title   string   `json:"title"`
	Artists []Artist `json:"artists"`
	Images  []Image  `json:"images"`
}

// Wantlist defines the structure for the entire wantlist response from Discogs.
type Wantlist struct {
	Wants []Want `json:"wants"`
}

// Want represents a single item in the user's wantlist.
type Want struct {
	ID               int              `json:"id"`
	BasicInformation BasicInformation `json:"basic_information"`
}

// BasicInformation contains the core details about a release.
type BasicInformation struct {
	Artists []Artist `json:"artists"`
	Title   string   `json:"title"`
	Year    int      `json:"year"`
}
```

### install.sh

```shell
#!/bin/bash
# Exit immediately if a command exits with a non-zero status.
set -e

# Get the absolute path of the directory containing this script.
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCRIPTS_DIR="$SKILL_DIR/scripts"
BIN_DIR="$SKILL_DIR/bin"
BINARY_PATH="$BIN_DIR/discogs-cli"

echo "==> Starting installation for discogs-cli skill..."

# 1. Create the bin directory
echo "==> Creating binary directory at $BIN_DIR"
mkdir -p "$BIN_DIR"

# 2. Navigate to the source directory
echo "==> Changing directory to $SCRIPTS_DIR"
cd "$SCRIPTS_DIR"

# 3. Build the Go binary
echo "==> Building Go binary..."
go build -o "$BINARY_PATH" .

# 4. Make the binary executable
chmod +x "$BINARY_PATH"

echo "==> Build complete. The binary is located at $BINARY_PATH"
echo "==> Installation successful!"
```

### package.json

```json
{
  "name": "@jrojas537/discogs-cli",
  "version": "1.3.1",
  "description": "Manage your Discogs vinyl record collection and wantlist from the command line.",
  "author": "jrojas537@gmail.com",
  "license": "MIT"
}
```

### scripts/cmd/art.go

```go
package cmd

import (
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"os"
	"path/filepath"
	"strconv"

	"github.com/spf13/cobra"
)

var artCmd = &cobra.Command{
	Use:   "art [release_id]",
	Short: "Fetches the album art for a given release ID.",
	Long:  `Fetches and displays the primary album art for a specific Discogs release ID. The image will be sent to the chat.`,
	Args:  cobra.ExactArgs(1),
	Run: func(cmd *cobra.Command, args []string) {
		releaseID, err := strconv.Atoi(args[0])
		if err != nil {
			fmt.Println("Error: Invalid Release ID. Must be a number.")
			return
		}

		client := &http.Client{}
		url := fmt.Sprintf("https://api.discogs.com/releases/%d", releaseID)
		req, err := http.NewRequest("GET", url, nil)
		if err != nil {
			fmt.Println("Error creating request:", err)
			return
		}

		// Discogs API requires a User-Agent header
		req.Header.Set("User-Agent", "OpenClawDiscogsCLI/1.2.0")

		resp, err := client.Do(req)
		if err != nil {
			fmt.Println("Error fetching release data:", err)
			return
		}
		defer resp.Body.Close()

		if resp.StatusCode != http.StatusOK {
			fmt.Printf("Error: Received non-200 status code: %d %s\n", resp.StatusCode, resp.Status)
			return
		}

		body, err := io.ReadAll(resp.Body)
		if err != nil {
			fmt.Println("Error reading response body:", err)
			return
		}

		var release Release
		if err := json.Unmarshal(body, &release); err != nil {
			fmt.Println("Error parsing JSON:", err)
			return
		}

		if len(release.Images) == 0 {
			fmt.Println("No images found for this release.")
			return
		}

		primaryImageURL := ""
		for _, img := range release.Images {
			if img.Type == "primary" {
				primaryImageURL = img.ResourceURL
				break
			}
		}

		if primaryImageURL == "" {
			// Fallback to the first image if no primary is found
			primaryImageURL = release.Images[0].ResourceURL
		}
		
		imageResp, err := http.Get(primaryImageURL)
		if err != nil {
			fmt.Println("Error downloading image:", err)
			return
		}
		defer imageResp.Body.Close()

		if imageResp.StatusCode != http.StatusOK {
			fmt.Println("Error: Failed to download image with status:", imageResp.Status)
			return
		}
		
		// Define the cache directory path within the OpenClaw workspace
		cacheDir := "/home/Ev05bot/.openclaw/workspace/art_cache/discogs"
		
		// Create the directory including any necessary parents
		if err := os.MkdirAll(cacheDir, os.ModePerm); err != nil {
			fmt.Println("Error creating cache directory:", err)
			return
		}

		// Save the image to the cache
		fileName := fmt.Sprintf("%d.jpg", releaseID)
		filePath := filepath.Join(cacheDir, fileName)

		file, err := os.Create(filePath)
		if err != nil {
			fmt.Println("Error creating file:", err)
			return
		}
		defer file.Close()

		_, err = io.Copy(file, imageResp.Body)
		if err != nil {
			fmt.Println("Error saving image:", err)
			return
		}
		
		// Print artist and title
		artistName := "Unknown Artist"
		if len(release.Artists) > 0 {
			artistName = release.Artists[0].Name
		}
		fmt.Printf("%s - %s\n", artistName, release.Title)

		// Output the MEDIA line for OpenClaw
		fmt.Printf("MEDIA: %s\n", filePath)
	},
}

func init() {
	releaseCmd.AddCommand(artCmd)
}
```

### scripts/cmd/collection.go

```go
package cmd

import (
	"github.com/spf13/cobra"
)

// collectionCmd represents the collection command
var collectionCmd = &cobra.Command{
	Use:   "collection",
	Short: "Work with your Discogs collection",
	Long:  `Provides subcommands to interact with your record collection, such as listing releases or folders.`,
}

func init() {
	rootCmd.AddCommand(collectionCmd)
}
```

### scripts/cmd/config.go

```go
package cmd

import (
	"fmt"
	"log"

	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

// configCmd represents the config command
var configCmd = &cobra.Command{
	Use:   "config",
	Short: "Manage CLI configuration",
	Long:  `Set or view configuration parameters like username and token.`,
}

var setCmd = &cobra.Command{
	Use:   "set",
	Short: "Set a configuration value",
	Long:  `Sets configuration values like the Discogs username and token and saves them to the config file.`,
	Run: func(cmd *cobra.Command, args []string) {
		token, _ := cmd.Flags().GetString("token")
		username, _ := cmd.Flags().GetString("username")

		if token != "" {
			viper.Set("token", token)
			fmt.Println("Set 'token' in config.")
		}
		if username != "" {
			viper.Set("username", username)
			fmt.Println("Set 'username' in config.")
		}

		if err := viper.WriteConfig(); err != nil {
			log.Fatalf("Error writing config file: %s", err)
		}
		fmt.Println("Configuration saved to:", viper.ConfigFileUsed())
	},
}

func init() {
	rootCmd.AddCommand(configCmd)
	configCmd.AddCommand(setCmd)

	setCmd.Flags().StringP("token", "t", "", "Discogs Personal Access Token")
	setCmd.Flags().StringP("username", "u", "", "Discogs Username")
}
```

### scripts/cmd/get.go

```go

package cmd

import (
	"fmt"
	"os"
	"text/tabwriter"
	"strconv"
	"github.com/spf13/cobra"
)

// getCmd represents the get command
var getCmd = &cobra.Command{
	Use:   "get [RELEASE_ID]",
	Short: "Get detailed information for a single release in your collection",
	Long: `Fetches and displays detailed information for a specific release in your Discogs collection,
including tracklist, genre, year, and lowest marketplace price.`,
	Args: cobra.ExactArgs(1), // Requires exactly one argument: the release ID
	Run: func(cmd *cobra.Command, args []string) {
		releaseID, err := strconv.Atoi(args[0])
		if err != nil {
			fmt.Println("Error: Invalid Release ID. Please provide a number.")
			os.Exit(1)
		}

		client := newDiscogsClient()
		release, err := client.Release(releaseID)
		if err != nil {
			fmt.Printf("Error getting release details: %v\n", err)
			os.Exit(1)
		}

		w := new(tabwriter.Writer)
		w.Init(os.Stdout, 0, 8, 2, '\t', 0)

		if len(release.Artists) > 0 {
			fmt.Fprintf(w, "Artist:\t%s\n", release.Artists[0].Name)
		}
		fmt.Fprintf(w, "Title:\t%s\n", release.Title)
		fmt.Fprintf(w, "ID:\t%d\n", release.ID)
		fmt.Fprintf(w, "Year:\t%d\n", release.Year)
		if len(release.Genres) > 0 {
			fmt.Fprintf(w, "Genre:\t%s\n", release.Genres[0])
		}
		if release.LowestPrice > 0 {
			fmt.Fprintf(w, "Lowest Price:\t$%.2f\n", release.LowestPrice)
		}
		if len(release.Images) > 0 {
			fmt.Fprintf(w, "Album Art:\t%s\n", release.Images[0].URI)
		}

		fmt.Fprintln(w, "\n--- Tracklist ---")
		for _, track := range release.Tracklist {
			fmt.Fprintf(w, "%s\t%s\t%s\n", track.Position, track.Title, track.Duration)
		}

		w.Flush()
	},
}

func init() {
	collectionCmd.AddCommand(getCmd)
}
```

### scripts/cmd/list.go

```go
package cmd

import (
	"fmt"
	"log"
	"os"
	"strconv"
	"text/tabwriter" // Import the standard library tabwriter

	"github.com/irlndts/go-discogs"
	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

// listCmd represents the list command
var listCmd = &cobra.Command{
	Use:   "list",
	Short: "List releases in a collection folder",
	Long:  `Lists all the releases within a specific folder of your Discogs collection. By default, it lists from the "All" folder.`,
	Run: func(cmd *cobra.Command, args []string) {
		token := viper.GetString("token")
		username := viper.GetString("username")

		if token == "" || username == "" {
			log.Fatalf("Error: 'token' and 'username' not set in config file. Please run 'discogs-cli config set'.")
		}

		folderID, _ := cmd.Flags().GetInt("folder")

		client, err := discogs.New(&discogs.Options{
			UserAgent: "OpenClawDiscogsSkill/1.0",
			Token:     token,
		})
		if err != nil {
			log.Fatalf("Error creating Discogs client: %v", err)
		}

		log.Printf("Fetching collection for user '%s' in folder %d...", username, folderID)
		items, err := client.CollectionItemsByFolder(username, folderID, nil)
		if err != nil {
			log.Fatalf("Error fetching items from folder %d: %v", folderID, err)
		}

		if len(items.Items) == 0 {
			fmt.Printf("No releases found in folder ID %d.\\n", folderID)
			return
		}

		// --- DISPLAY RESULTS using text/tabwriter ---
		// 1. Initialize a new tabwriter.
		w := new(tabwriter.Writer)
		
		// 2. Set the output destination and formatting parameters.
		//    The minwidth, tabwidth, padding, and padchar control alignment.
		w.Init(os.Stdout, 0, 8, 2, ' ', 0)

		// 3. Print the table headers, separated by tabs.
		fmt.Fprintln(w, "ARTIST\tTITLE\tID")
		fmt.Fprintln(w, "------\t-----\t--")

		// 4. Loop through the data and print each row.
		for _, release := range items.Items {
			artist := "Unknown Artist"
			if len(release.BasicInformation.Artists) > 0 {
				artist = release.BasicInformation.Artists[0].Name
			}
			idStr := strconv.Itoa(release.ID)
			// Each value is separated by a tab `\\t`.
			fmt.Fprintf(w, "%s\t%s\t%s\\n", artist, release.BasicInformation.Title, idStr)
		}
		
		// 5. Flush the writer to ensure all buffered output is written.
		w.Flush()
	},
}

func init() {
	collectionCmd.AddCommand(listCmd)
	listCmd.Flags().IntP("folder", "f", 0, "ID of the folder to list releases from (default: 0 for 'All')")
}
```

### scripts/cmd/listFolders.go

```go
package cmd

import (
	"fmt"
	"log"

	"github.com/irlndts/go-discogs"
	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

// listFoldersCmd represents the list-folders command
var listFoldersCmd = &cobra.Command{
	Use:   "list-folders",
	Short: "List all collection folders",
	Long:  `Retrieves and displays all folders in your Discogs collection, along with their record counts.`,
	Run: func(cmd *cobra.Command, args []string) {
		// Get credentials from viper config
		token := viper.GetString("token")
		username := viper.GetString("username")

		if token == "" || username == "" {
			log.Fatalf("Error: 'token' and 'username' not set. Please run 'discogs-cli config set'.")
		}

		// --- CLIENT SETUP ---
		client, err := discogs.New(&discogs.Options{
			UserAgent: "OpenClawDiscogsSkill/1.0",
			Token:     token,
		})
		if err != nil {
			log.Fatalf("Error creating Discogs client: %v", err)
		}

		// --- FETCH DATA ---
		log.Printf("Fetching collection folders for user: %s...", username)
		folders, err := client.CollectionFolders(username)
		if err != nil {
			log.Fatalf("Error fetching collection folders: %v", err)
		}

		// --- DISPLAY RESULTS ---
		if len(folders.Folders) == 0 {
			fmt.Println("No collection folders found.")
			return
		}

		fmt.Println("\\n--- Collection Folders ---")
		for _, folder := range folders.Folders {
			fmt.Printf("- %s (ID: %d, Count: %d)\\n", folder.Name, folder.ID, folder.Count)
		}
	},
}

func init() {
	collectionCmd.AddCommand(listFoldersCmd)
}
```

### scripts/cmd/release.go

```go
package cmd

import (
	"fmt"
	"github.com/spf13/cobra"
)

// releaseCmd represents the release command
var releaseCmd = &cobra.Command{
	Use:   "release",
	Short: "Get details for a specific release.",
	Long:  `The release command provides subcommands to get information about a specific Discogs release, such as its details or album art.`,
	Run: func(cmd *cobra.Command, args []string) {
		fmt.Println("Release command requires a subcommand. See --help for details.")
	},
}

func init() {
	rootCmd.AddCommand(releaseCmd)
}
```

### scripts/cmd/root.go

```go
package cmd

import (
	"fmt"
	"os"

	"github.com/mitchellh/go-homedir"
	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

var (
	cfgFile string

	// rootCmd represents the base command when called without any subcommands
	rootCmd = &cobra.Command{
		Use:   "discogs-cli",
		Short: "A CLI tool to manage your Discogs collection.",
		Long:  `discogs-cli is a command-line interface for interacting with the Discogs API, allowing you to manage and view your record collection.`,
	}
)

// Execute adds all child commands to the root command and sets flags appropriately.
// This is called by main.main(). It only needs to happen once to the rootCmd.
func Execute() {
	if err := rootCmd.Execute(); err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
}

func init() {
	cobra.OnInitialize(initConfig)
	rootCmd.PersistentFlags().StringVar(&cfgFile, "config", "", "config file (default is $HOME/.config/discogs-cli/config.yaml)")
}

// initConfig reads in config file and ENV variables if set.
func initConfig() {
	if cfgFile != "" {
		// Use config file from the flag.
		viper.SetConfigFile(cfgFile)
	} else {
		// Find home directory.
		home, err := homedir.Dir()
		if err != nil {
			fmt.Println(err)
			os.Exit(1)
		}

		// Search config in home directory with name ".config/discogs-cli" (without extension).
		configPath := home + "/.config/discogs-cli"
		viper.AddConfigPath(configPath)
		viper.SetConfigName("config")
		viper.SetConfigType("yaml")

		// Create the config file if it doesn't exist
		os.MkdirAll(configPath, os.ModePerm)
		viper.SafeWriteConfig()
	}

	viper.AutomaticEnv() // read in environment variables that match

	// If a config file is found, read it in.
	if err := viper.ReadInConfig(); err == nil {
		fmt.Println("Using config file:", viper.ConfigFileUsed())
	}
}
```

### scripts/cmd/search.go

```go
package cmd

import (
	"fmt"
	"log"
	"os"
	"strconv"
	"text/tabwriter"

	"github.com/irlndts/go-discogs"
	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

// searchType will hold the value from the --type flag.
var searchType string

// searchCmd represents the search command.
var searchCmd = &cobra.Command{
	Use:   "search [query]",
	Short: "Search the Discogs database",
	Long:  `Search for releases, artists, or labels on Discogs.`,
	Args:  cobra.ExactArgs(1), // Requires exactly one argument: the search query.
	Run: func(cmd *cobra.Command, args []string) {
		// Ensure the user is configured with an auth token.
		token := viper.GetString("token")
		if token == "" {
			log.Fatalf("Error: 'token' not set in config file. Please run 'discogs-cli config set'.")
		}

		// Initialize the Discogs API client.
		client, err := discogs.New(&discogs.Options{
			UserAgent: "OpenClawDiscogsSkill/1.0",
			Token:     token,
		})
		if err != nil {
			log.Fatalf("Error creating Discogs client: %v", err)
		}

		// Prepare the search request struct.
		searchRequest := discogs.SearchRequest{
			Q:    args[0],    // The search query from the command line.
			Type: searchType, // The type from the --type flag.
		}

		// Execute the search against the Discogs API.
		results, err := client.Search(searchRequest)
		if err != nil {
			log.Fatalf("Error searching: %v", err)
		}

		if len(results.Results) == 0 {
			fmt.Println("No results found.")
			return
		}

		// Format the output into a clean table.
		w := new(tabwriter.Writer)
		w.Init(os.Stdout, 0, 8, 2, ' ', 0)
		fmt.Fprintln(w, "ID\tTITLE\tYEAR\tTYPE")
		fmt.Fprintln(w, "--\t-----\t----\t----")

		for _, result := range results.Results {
			idStr := strconv.Itoa(result.ID)
			fmt.Fprintf(w, "%s\t%s\t%s\t%s\n", idStr, result.Title, result.Year, result.Type)
		}
		w.Flush()
	},
}

// init registers the search command with the root command and sets up its flags.
func init() {
	rootCmd.AddCommand(searchCmd)
	// Defines the --type flag, which can also be used as -t. Defaults to "release".
	searchCmd.Flags().StringVarP(&searchType, "type", "t", "release", "The type of item to search for (release, artist, label)")
}
```

### scripts/cmd/sync.go

```go

package cmd

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"time"

	"github.com/schollz/progressbar/v3"
	"github.com/spf13/cobra"
	"github.com/spf13/viper"
	"github.com/irlndts/go-discogs"
)

const (
	cacheFileName = "discogs_cache.json"
)

type Cache struct {
	Timestamp time.Time         `json:"timestamp"`
	Releases  map[int]*discogs.Release `json:"releases"`
}

// syncCmd represents the sync command
var syncCmd = &cobra.Command{
	Use:   "sync",
	Short: "Sync collection details to a local cache",
	Long: `Fetches detailed information for every release in your Discogs collection and saves it
to a local cache file (~/.cache/discogs-cli/discogs_cache.json).
This will be slow on the first run.`,
	Run: func(cmd *cobra.Command, args []string) {
		client := newDiscogsClient()
		username := viper.GetString("username")

		fmt.Println("Fetching collection item list...")
		collectionItems, err := client.CollectionItemsByFolder(username, 0, nil)
		if err != nil {
			fmt.Printf("Error fetching collection list: %v\n", err)
			os.Exit(1)
		}

		cache := &Cache{
			Releases: make(map[int]*discogs.Release),
		}

		bar := progressbar.NewOptions(len(collectionItems.Items),
			progressbar.OptionSetDescription("Syncing release details..."),
			progressbar.OptionSetRenderBlankState(true),
		)

		for _, item := range collectionItems.Items {
			release, err := client.Release(item.ID)
			if err != nil {
				fmt.Printf("\nWarning: Could not fetch details for release ID %d: %v\n", item.ID, err)
				continue // Skip this item if there's an error
			}
			cache.Releases[item.ID] = release
			bar.Add(1)
		}

		cache.Timestamp = time.Now()
		
		cacheDir, err := os.UserCacheDir()
		if err != nil {
			fmt.Printf("\nError getting user cache directory: %v\n", err)
			os.Exit(1)
		}
		cliCacheDir := filepath.Join(cacheDir, "discogs-cli")
		if err := os.MkdirAll(cliCacheDir, 0755); err != nil {
			fmt.Printf("\nError creating cache directory: %v\n", err)
			os.Exit(1)
		}

		cacheFilePath := filepath.Join(cliCacheDir, cacheFileName)
		file, err := os.Create(cacheFilePath)
		if err != nil {
			fmt.Printf("\nError creating cache file: %v\n", err)
			os.Exit(1)
		}
		defer file.Close()

		encoder := json.NewEncoder(file)
		if err := encoder.Encode(cache); err != nil {
			fmt.Printf("\nError writing to cache file: %v\n", err)
			os.Exit(1)
		}

		fmt.Printf("\nSync complete. Cached %d releases to %s\n", len(cache.Releases), cacheFilePath)
	},
}

func init() {
	collectionCmd.AddCommand(syncCmd)
}
```

### scripts/cmd/value.go

```go

package cmd

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"text/tabwriter"
	"time"

	"github.com/spf13/cobra"
)

// valueCmd represents the value command
var valueCmd = &cobra.Command{
	Use:   "value",
	Short: "Calculate the total estimated value of the collection from cache",
	Long: `Reads the local cache (created by the 'sync' command) to calculate the total
estimated value of the collection based on the 'Lowest Price' for each item.
If the cache is missing or old, it will prompt you to run the sync command.`,
	Run: func(cmd *cobra.Command, args []string) {
		cacheDir, err := os.UserCacheDir()
		if err != nil {
			fmt.Printf("Error getting user cache directory: %v\n", err)
			os.Exit(1)
		}
		cliCacheDir := filepath.Join(cacheDir, "discogs-cli")
		cacheFilePath := filepath.Join(cliCacheDir, cacheFileName)

		file, err := os.Open(cacheFilePath)
		if err != nil {
			fmt.Println("Error: Cache file not found.")
			fmt.Println("Please run 'discogs-cli collection sync' first to build the cache.")
			os.Exit(1)
		}
		defer file.Close()

		var cache Cache
		decoder := json.NewDecoder(file)
		if err := decoder.Decode(&cache); err != nil {
			fmt.Printf("Error reading cache file: %v\n", err)
			os.Exit(1)
		}

		w := new(tabwriter.Writer)
		w.Init(os.Stdout, 0, 8, 2, ' ', 0)

		fmt.Fprintln(w, "ARTIST\tTITLE\tID\tLOWEST PRICE")
		fmt.Fprintln(w, "------\t-----\t--\t------------")
		
		var totalValue float64
		for _, release := range cache.Releases {
			artist := "Unknown"
			if len(release.Artists) > 0 {
				artist = release.Artists[0].Name
			}
			priceStr := "N/A"
			if release.LowestPrice > 0 {
				priceStr = fmt.Sprintf("$%.2f", release.LowestPrice)
				totalValue += release.LowestPrice
			}
			
			fmt.Fprintf(w, "%s\t%s\t%d\t%s\n", artist, release.Title, release.ID, priceStr)
		}
		
		w.Flush()

		fmt.Println("---------------------------------------------------------")
		fmt.Printf("TOTAL ESTIMATED COLLECTION VALUE: $%.2f\n", totalValue)
		fmt.Printf("(Based on cache from: %s)\n", cache.Timestamp.Format(time.RFC1123))

	},
}

func init() {
	collectionCmd.AddCommand(valueCmd)
}
```

### scripts/cmd/wantlist.go

```go
package cmd

import (
	"fmt"
	"log"
	"os"
	"strconv"
	"text/tabwriter"

	"github.com/jrojas537/discogs-cli/discogs"
	"github.com/spf13/cobra"
	"github.com/spf13/viper"
)

// wantlistCmd represents the base command for wantlist operations.
var wantlistCmd = &cobra.Command{
	Use:   "wantlist",
	Short: "Manage your Discogs wantlist",
	Long:  `Provides subcommands to list, add, or remove items from your wantlist.`,
}

// wantlistListCmd handles listing all items in the wantlist.
var wantlistListCmd = &cobra.Command{
	Use:   "list",
	Short: "List items in your wantlist",
	Run: func(cmd *cobra.Command, args []string) {
		username := viper.GetString("username")
		client := discogs.NewClient()
		url := fmt.Sprintf("https://api.discogs.com/users/%s/wants", username)

		var wantlist discogs.Wantlist
		err := client.WantlistRequest("GET", url, &wantlist)
		if err != nil {
			log.Fatalf("Error fetching wantlist: %v", err)
		}

		if len(wantlist.Wants) == 0 {
			fmt.Println("Wantlist is empty.")
			return
		}

		// Format and print the output in a table.
		w := tabwriter.NewWriter(os.Stdout, 0, 0, 3, ' ', 0)
		fmt.Fprintln(w, "ID\tARTIST\tTITLE\tYEAR")
		fmt.Fprintln(w, "--\t------\t-----\t----")
		for _, want := range wantlist.Wants {
			artist := "Unknown Artist"
			if len(want.BasicInformation.Artists) > 0 {
				artist = want.BasicInformation.Artists[0].Name
			}
			fmt.Fprintf(w, "%d\t%s\t%s\t%d\n", want.ID, artist, want.BasicInformation.Title, want.BasicInformation.Year)
		}
		w.Flush()
	},
}

// wantlistAddCmd handles adding a release to the wantlist.
var wantlistAddCmd = &cobra.Command{
	Use:   "add [release_id]",
	Short: "Add a release to your wantlist",
	Args:  cobra.ExactArgs(1),
	Run: func(cmd *cobra.Command, args []string) {
		username := viper.GetString("username")
		client := discogs.NewClient()
		releaseID := args[0]
		url := fmt.Sprintf("https://api.discogs.com/users/%s/wants/%s", username, releaseID)

		err := client.WantlistRequest("PUT", url, nil)
		if err != nil {
			log.Fatalf("Error adding to wantlist: %v", err)
		}
		fmt.Printf("Successfully added release %s to wantlist.\n", releaseID)
	},
}

// wantlistRemoveCmd handles removing a release from the wantlist.
var wantlistRemoveCmd = &cobra.Command{
	Use:   "remove [release_id]",
	Short: "Remove a release from your wantlist",
	Args:  cobra.ExactArgs(1),
	Run: func(cmd *cobra.Command, args []string) {
		username := viper.GetString("username")
		client := discogs.NewClient()
		releaseID := args[0]
		url := fmt.Sprintf("https://api.discogs.com/users/%s/wants/%s", username, releaseID)

		err := client.WantlistRequest("DELETE", url, nil)
		if err != nil {
			log.Fatalf("Error removing from wantlist: %v", err)
		}
		fmt.Printf("Successfully removed release %s from wantlist.\n", releaseID)
	},
}

func init() {
	rootCmd.AddCommand(wantlistCmd)
	wantlistCmd.AddCommand(wantlistListCmd)
	wantlistCmd.AddCommand(wantlistAddCmd)
	wantlistCmd.AddCommand(wantlistRemoveCmd)
}
```

### scripts/main.go

```go
package main

import (
	"discogs-cli/cmd"
)

func main() {
	cmd.Execute()
}
```

