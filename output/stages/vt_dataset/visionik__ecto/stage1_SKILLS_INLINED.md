---
name: ecto
description: Ghost.io Admin API CLI for managing blog posts, pages, tags, and content.
---

# ecto - Ghost.io Admin API CLI

Manage Ghost.io blogs via the Admin API. Supports multi-site configuration, markdown-to-HTML conversion, and JSON output for scripting.

## Quick Reference

### Authentication
```bash
ecto auth add <name> --url <ghost-url> --key <admin-api-key>
ecto auth list
ecto auth default <name>
ecto auth remove <name>
```

Environment overrides: `GHOST_URL`, `GHOST_ADMIN_KEY`, `GHOST_SITE`

### Posts
```bash
ecto posts [--status draft|published|scheduled|all] [--limit N] [--json]
ecto post <id|slug> [--json] [--body]
ecto post create --title "Title" [--markdown-file file.md] [--stdin-format markdown] [--tag tag1,tag2] [--status draft|published]
ecto post edit <id|slug> [--title "New Title"] [--markdown-file file.md] [--status draft|published]
ecto post delete <id|slug> [--force]
ecto post publish <id|slug>
ecto post unpublish <id|slug>
ecto post schedule <id|slug> --at "2025-01-25T10:00:00Z"
```

### Pages
```bash
ecto pages [--status draft|published|all] [--limit N] [--json]
ecto page <id|slug> [--json] [--body]
ecto page create --title "Title" [--markdown-file file.md] [--status draft|published]
ecto page edit <id|slug> [--title "New Title"] [--markdown-file file.md]
ecto page delete <id|slug> [--force]
ecto page publish <id|slug>
```

### Tags
```bash
ecto tags [--json]
ecto tag <id|slug> [--json]
ecto tag create --name "Tag Name" [--description "desc"]
ecto tag edit <id|slug> [--name "New Name"] [--description "desc"]
ecto tag delete <id|slug> [--force]
```

### Images
```bash
ecto image upload <path> [--json]
```

### Site Info
```bash
ecto site [--json]
ecto settings [--json]
ecto users [--json]
ecto user <id|slug> [--json]
ecto newsletters [--json]
ecto newsletter <id> [--json]
```

### Webhooks
```bash
ecto webhook create --event <event> --target-url <url> [--name "Hook Name"]
ecto webhook delete <id> [--force]
```

Events: `post.published`, `post.unpublished`, `post.added`, `post.deleted`, `page.published`, etc.

## Multi-Site
Use `--site <name>` to target a specific configured site:
```bash
ecto posts --site blog2
```

## Common Workflows

Create and publish from markdown:
```bash
ecto post create --title "My Post" --markdown-file post.md --tag blog --status published
```

Pipe content from stdin:
```bash
echo "# Hello World" | ecto post create --title "Quick Post" --stdin-format markdown
```

Schedule a post:
```bash
ecto post schedule future-post --at "2025-02-01T09:00:00Z"
```

Batch publish drafts:
```bash
for id in $(ecto posts --status draft --json | jq -r '.posts[].id'); do
  ecto post publish "$id"
done
```

## Limitations
- Ghost API does not support listing images or webhooks
- Member/subscription management not available via Admin API
- Read-only access to users

## Full Docs
Run `ecto --ai-help` for comprehensive documentation.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to ecto will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-01-26

### Added
- Multi-site configuration (`ecto auth add/list/default/remove`)
- Posts management (list, get, create, edit, delete, publish, unpublish)
- Pages management
- Tags management
- Images upload
- Webhooks (create/delete)
- Settings, users, newsletters queries
- Markdown-to-HTML conversion
- JSON output for scripting
- `--feature-image` flag for post editing
- SKILL.md for Clawdbot integration

[Unreleased]: https://github.com/visionik/ecto/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/visionik/ecto/releases/tag/v0.1.0

### README.md

# ecto

Command-line interface for the https://ghost.io Admin API.

Manage your Ghost blog from the terminal: create posts, publish pages, upload images, and more.

## Installation

```bash
go install github.com/visionik/ecto@latest
```

Or build from source:

```bash
git clone https://github.com/visionik/ecto
cd ecto
go build -o ecto .
```

## Quick Start

### 1. Get your Admin API key

Ghost Admin → Settings → Integrations → Add Custom Integration

Copy the Admin API Key (format: `id:secret`)

### 2. Configure ecto

```bash
ecto auth add mysite --url https://mysite.ghost.io --key 1234567890abcdef:abcdef1234567890
ecto auth default mysite
```

### 3. Start using it

```bash
# List posts
ecto posts

# Create a post from markdown
ecto post create --title "Hello World" --markdown-file post.md --status published

# Publish a draft
ecto post publish my-draft-slug
```

## Commands

### Authentication

```bash
ecto auth add <name> --url <ghost-url> --key <admin-api-key>
ecto auth list
ecto auth default <name>
ecto auth remove <name>
```

### Posts

```bash
ecto posts [--status draft|published|scheduled|all] [--limit N] [--json]
ecto post <id|slug> [--json] [--body]
ecto post create --title "Title" [--markdown-file file.md] [--tag tag1,tag2] [--status draft|published]
ecto post edit <id|slug> [--title "New Title"] [--markdown-file file.md] [--status draft|published]
ecto post delete <id|slug> [--force]
ecto post publish <id|slug>
ecto post unpublish <id|slug>
ecto post schedule <id|slug> --at "2025-01-25T10:00:00Z"
```

### Pages

```bash
ecto pages [--status draft|published|all] [--limit N] [--json]
ecto page <id|slug> [--json] [--body]
ecto page create --title "Title" [--markdown-file file.md] [--status draft|published]
ecto page edit <id|slug> [--title "New Title"] [--markdown-file file.md]
ecto page delete <id|slug> [--force]
ecto page publish <id|slug>
```

### Tags

```bash
ecto tags [--json]
ecto tag <id|slug> [--json]
ecto tag create --name "Tag Name" [--description "desc"]
ecto tag edit <id|slug> [--name "New Name"] [--description "desc"]
ecto tag delete <id|slug> [--force]
```

### Images

```bash
ecto image upload <path> [--json]
```

### Site Info

```bash
ecto site [--json]
ecto settings [--json]
ecto users [--json]
ecto user <id|slug> [--json]
ecto newsletters [--json]
ecto newsletter <id> [--json]
```

### Webhooks

```bash
ecto webhook create --event <event> --target-url <url> [--name "Hook Name"]
ecto webhook delete <id> [--force]
```

## Multi-Site Support

Configure multiple sites and switch between them:

```bash
ecto auth add production --url https://blog.example.com --key xxx
ecto auth add staging --url https://staging.example.com --key yyy

# Use --site flag
ecto posts --site staging
ecto post create --title "Test" --site staging
```

## Environment Variables

Override config with environment variables:

- `GHOST_URL` - Ghost site URL
- `GHOST_ADMIN_KEY` - Admin API key (id:secret format)
- `GHOST_SITE` - Site name from config

## JSON Output

All read commands support `--json` for scripting:

```bash
# Get all post titles
ecto posts --json | jq -r '.posts[].title'

# Batch publish drafts
for id in $(ecto posts --status draft --json | jq -r '.posts[].id'); do
  ecto post publish "$id"
done
```

## Common Workflows

### Create and publish from markdown

```bash
ecto post create --title "My Post" --markdown-file post.md --tag blog --status published
```

### Pipe content from stdin

```bash
echo "# Quick Note" | ecto post create --title "Quick Note" --stdin-format markdown
```

### Schedule a post

```bash
ecto post create --title "Future Post" --markdown-file post.md
ecto post schedule future-post --at "2025-02-01T09:00:00Z"
```

## AI Integration

For LLM/AI agents, use `--ai-help` to get comprehensive documentation:

```bash
ecto --ai-help
```

## Configuration

Config file location: `~/.config/ecto/config.json`

```json
{
  "default_site": "mysite",
  "sites": {
    "mysite": {
      "name": "mysite",
      "url": "https://mysite.ghost.io",
      "api_key": "id:secret"
    }
  }
}
```

## Requirements

- Go 1.21+
- Ghost 5.x (Admin API v5)

## Library

ecto is built on [libecto](https://github.com/visionik/libecto), a Go library for the Ghost Admin API. Use libecto directly for programmatic access.

## License

MIT


## [Inlined Source Files]

### Taskfile.yml

```yaml
version: '3'
set: [errexit, nounset, pipefail]

tasks:
  default:
    desc: List all tasks
    cmds: [task --list]
    silent: true

  build:
    desc: Build the binary
    cmds: [go build -o ecto .]

  test:
    desc: Run all tests
    cmds: [go test ./... -v]

  test:coverage:
    desc: Run tests with coverage (! ≥85%)
    cmds:
      - go test ./... -coverprofile=coverage.out -covermode=atomic
      - go tool cover -func=coverage.out

  fmt:
    desc: Format code
    cmds: [gofmt -w .]

  lint:
    desc: Lint code
    cmds: [go vet ./...]

  quality:
    desc: All quality checks
    deps: [fmt, lint, test]

  check:
    desc: Pre-commit checks (! run before commits)
    deps: [fmt, lint, test:coverage]
```

### _meta.json

```json
{
  "owner": "visionik",
  "slug": "ecto",
  "displayName": "Ecto",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769419648757,
    "commit": "https://github.com/clawdbot/skills/commit/f2bdcbfb19d026f01114c91413c5f5fa64493262"
  },
  "history": []
}
```

### cmd/auth.go

```go
package cmd

import (
	"fmt"

	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
)

var authCmd = &cobra.Command{
	Use:   "auth",
	Short: "Manage site authentication",
}

var authAddCmd = &cobra.Command{
	Use:   "add <name>",
	Short: "Add a new site configuration",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		name := args[0]
		url, _ := cmd.Flags().GetString("url")
		key, _ := cmd.Flags().GetString("key")

		if url == "" || key == "" {
			return fmt.Errorf("--url and --key are required")
		}

		cfg, err := config.Load()
		if err != nil {
			return err
		}

		if err := cfg.AddSite(name, url, key); err != nil {
			return err
		}

		printf("Added site %q\n", name)
		if cfg.DefaultSite == name {
			println("Set as default site")
		}
		return nil
	},
}

var authListCmd = &cobra.Command{
	Use:   "list",
	Short: "List configured sites",
	RunE: func(cmd *cobra.Command, args []string) error {
		cfg, err := config.Load()
		if err != nil {
			return err
		}

		if len(cfg.Sites) == 0 {
			println("No sites configured. Use 'ecto auth add' to add one.")
			return nil
		}

		for name, site := range cfg.Sites {
			marker := "  "
			if name == cfg.DefaultSite {
				marker = "* "
			}
			printf("%s%s: %s\n", marker, name, site.URL)
		}
		return nil
	},
}

var authDefaultCmd = &cobra.Command{
	Use:   "default <name>",
	Short: "Set the default site",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		name := args[0]

		cfg, err := config.Load()
		if err != nil {
			return err
		}

		if err := cfg.SetDefault(name); err != nil {
			return err
		}

		printf("Default site set to %q\n", name)
		return nil
	},
}

var authRemoveCmd = &cobra.Command{
	Use:   "remove <name>",
	Short: "Remove a site configuration",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		name := args[0]

		cfg, err := config.Load()
		if err != nil {
			return err
		}

		if _, ok := cfg.Sites[name]; !ok {
			return fmt.Errorf("site %q not found", name)
		}

		if err := cfg.RemoveSite(name); err != nil {
			return err
		}

		printf("Removed site %q\n", name)
		return nil
	},
}

func init() {
	authAddCmd.Flags().String("url", "", "Ghost site URL")
	authAddCmd.Flags().String("key", "", "Admin API key")

	authCmd.AddCommand(authAddCmd)
	authCmd.AddCommand(authListCmd)
	authCmd.AddCommand(authDefaultCmd)
	authCmd.AddCommand(authRemoveCmd)
	rootCmd.AddCommand(authCmd)
}
```

### cmd/auth_test.go

```go
package cmd

import (
	"os"
	"path/filepath"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
	"github.com/visionik/ecto/internal/config"
)

func TestAuthAddCmd(t *testing.T) {
	// Use a temp config directory
	tmpDir := t.TempDir()
	origXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", origXDG)

	// Clear env vars to avoid interference
	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Unsetenv("GHOST_URL")
	os.Unsetenv("GHOST_ADMIN_KEY")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
		errMsg  string
	}{
		{
			name:    "add site",
			args:    []string{"auth", "add", "mysite", "--url", "https://mysite.ghost.io", "--key", "abc:def123456789012345678901234567"},
			wantOut: []string{"Added site", "mysite", "Set as default site"},
			wantErr: false,
		},
		{
			name:    "add site missing url",
			args:    []string{"auth", "add", "mysite", "--key", "abc:def123456789012345678901234567"},
			wantErr: true,
			errMsg:  "--url and --key are required",
		},
		{
			name:    "add site missing key",
			args:    []string{"auth", "add", "mysite", "--url", "https://mysite.ghost.io"},
			wantErr: true,
			errMsg:  "--url and --key are required",
		},
		{
			name:    "add site missing name",
			args:    []string{"auth", "add"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			// Clean up config between tests
			configPath := filepath.Join(tmpDir, "ecto", "config.json")
			os.Remove(configPath)

			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				if tt.errMsg != "" {
					assert.Contains(t, err.Error(), tt.errMsg)
				}
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}

			// Verify config was written
			cfg, err := config.LoadFromPath(configPath)
			require.NoError(t, err)
			assert.Contains(t, cfg.Sites, "mysite")
		})
	}
}

func TestAuthListCmd(t *testing.T) {
	tmpDir := t.TempDir()
	origXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", origXDG)

	// Clear env vars
	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Unsetenv("GHOST_URL")
	os.Unsetenv("GHOST_ADMIN_KEY")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	tests := []struct {
		name    string
		setup   func(t *testing.T)
		wantOut []string
	}{
		{
			name: "list empty",
			setup: func(t *testing.T) {
				// Don't create any config
			},
			wantOut: []string{"No sites configured"},
		},
		{
			name: "list sites",
			setup: func(t *testing.T) {
				cfg := &config.Config{
					DefaultSite: "site1",
					Sites: map[string]config.Site{
						"site1": {Name: "site1", URL: "https://site1.ghost.io", APIKey: "k1:s1"},
						"site2": {Name: "site2", URL: "https://site2.ghost.io", APIKey: "k2:s2"},
					},
				}
				configPath := filepath.Join(tmpDir, "ecto", "config.json")
				err := cfg.SaveToPath(configPath)
				require.NoError(t, err)
			},
			wantOut: []string{"* site1:", "site1.ghost.io", "site2:", "site2.ghost.io"},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			// Clean up config between tests
			configPath := filepath.Join(tmpDir, "ecto", "config.json")
			os.Remove(configPath)

			if tt.setup != nil {
				tt.setup(t)
			}

			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, "auth", "list")
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestAuthDefaultCmd(t *testing.T) {
	tmpDir := t.TempDir()
	origXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", origXDG)

	// Clear env vars
	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Unsetenv("GHOST_URL")
	os.Unsetenv("GHOST_ADMIN_KEY")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	// Setup config with multiple sites
	cfg := &config.Config{
		DefaultSite: "site1",
		Sites: map[string]config.Site{
			"site1": {Name: "site1", URL: "https://site1.ghost.io", APIKey: "k1:s1"},
			"site2": {Name: "site2", URL: "https://site2.ghost.io", APIKey: "k2:s2"},
		},
	}
	configPath := filepath.Join(tmpDir, "ecto", "config.json")
	err := cfg.SaveToPath(configPath)
	require.NoError(t, err)

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
		errMsg  string
	}{
		{
			name:    "set default",
			args:    []string{"auth", "default", "site2"},
			wantOut: []string{"Default site set to", "site2"},
			wantErr: false,
		},
		{
			name:    "set nonexistent default",
			args:    []string{"auth", "default", "nonexistent"},
			wantErr: true,
			errMsg:  "not found",
		},
		{
			name:    "missing site name",
			args:    []string{"auth", "default"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			// Reset config
			err := cfg.SaveToPath(configPath)
			require.NoError(t, err)

			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				if tt.errMsg != "" {
					assert.Contains(t, err.Error(), tt.errMsg)
				}
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestAuthRemoveCmd(t *testing.T) {
	tmpDir := t.TempDir()
	origXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", origXDG)

	// Clear env vars
	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Unsetenv("GHOST_URL")
	os.Unsetenv("GHOST_ADMIN_KEY")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	tests := []struct {
		name    string
		setup   func(t *testing.T)
		args    []string
		wantOut []string
		wantErr bool
		errMsg  string
	}{
		{
			name: "remove site",
			setup: func(t *testing.T) {
				cfg := &config.Config{
					DefaultSite: "mysite",
					Sites: map[string]config.Site{
						"mysite": {Name: "mysite", URL: "https://mysite.ghost.io", APIKey: "k:s"},
					},
				}
				configPath := filepath.Join(tmpDir, "ecto", "config.json")
				err := cfg.SaveToPath(configPath)
				require.NoError(t, err)
			},
			args:    []string{"auth", "remove", "mysite"},
			wantOut: []string{"Removed site", "mysite"},
			wantErr: false,
		},
		{
			name: "remove nonexistent site",
			setup: func(t *testing.T) {
				cfg := &config.Config{
					Sites: make(map[string]config.Site),
				}
				configPath := filepath.Join(tmpDir, "ecto", "config.json")
				err := cfg.SaveToPath(configPath)
				require.NoError(t, err)
			},
			args:    []string{"auth", "remove", "nonexistent"},
			wantErr: true,
			errMsg:  "not found",
		},
		{
			name:    "remove missing name",
			args:    []string{"auth", "remove"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			// Clean up config between tests
			configPath := filepath.Join(tmpDir, "ecto", "config.json")
			os.Remove(configPath)

			if tt.setup != nil {
				tt.setup(t)
			}

			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				if tt.errMsg != "" {
					assert.Contains(t, err.Error(), tt.errMsg)
				}
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

// Test auth parent command
func TestAuthCmd(t *testing.T) {
	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "auth", "--help")
	require.NoError(t, err)
	assert.Contains(t, stdout, "Manage site authentication")
	assert.Contains(t, stdout, "add")
	assert.Contains(t, stdout, "list")
	assert.Contains(t, stdout, "default")
	assert.Contains(t, stdout, "remove")
}
```

### cmd/images.go

```go
package cmd

import (
	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
)

var imageCmd = &cobra.Command{
	Use:   "image",
	Short: "Manage images",
}

var imageUploadCmd = &cobra.Command{
	Use:   "upload <path>",
	Short: "Upload an image",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		resp, err := client.UploadImage(args[0])
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(resp)
		}

		if len(resp.Images) > 0 {
			printf("Uploaded: %s\n", resp.Images[0].URL)
		}
		return nil
	},
}

func init() {
	imageUploadCmd.Flags().Bool("json", false, "Output as JSON")

	imageCmd.AddCommand(imageUploadCmd)
	rootCmd.AddCommand(imageCmd)
}
```

### cmd/images_test.go

```go
package cmd

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)
func TestImageUploadCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	// Create a temp image file for testing
	tmpDir := t.TempDir()
	imgFile := filepath.Join(tmpDir, "test.png")
	// Create a minimal PNG file (1x1 pixel)
	pngData := []byte{
		0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0x00, 0x00, 0x00, 0x0d, 0x49, 0x48, 0x44, 0x52,
		0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x01, 0x08, 0x02, 0x00, 0x00, 0x00, 0x90, 0x77, 0x53,
		0xde, 0x00, 0x00, 0x00, 0x0c, 0x49, 0x44, 0x41, 0x54, 0x08, 0xd7, 0x63, 0xf8, 0xff, 0xff, 0x3f,
		0x00, 0x05, 0xfe, 0x02, 0xfe, 0xdc, 0xcc, 0x59, 0xe7, 0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e,
		0x44, 0xae, 0x42, 0x60, 0x82,
	}
	err := os.WriteFile(imgFile, pngData, 0644)
	require.NoError(t, err)

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "upload image",
			args:    []string{"image", "upload", imgFile},
			wantOut: []string{"Uploaded:", "https://test.ghost.io/images/uploaded.png"},
			wantErr: false,
		},
		{
			name:    "upload image with json",
			args:    []string{"image", "upload", imgFile, "--json"},
			wantOut: []string{`"images"`, `"url"`},
			wantErr: false,
		},
		{
			name:    "upload missing path",
			args:    []string{"image", "upload"},
			wantErr: true,
		},
		{
			name:    "upload nonexistent file",
			args:    []string{"image", "upload", "/nonexistent/image.png"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

// Test image parent command
func TestImageCmd(t *testing.T) {
	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "image", "--help")
	require.NoError(t, err)
	assert.Contains(t, stdout, "Manage images")
	assert.Contains(t, stdout, "upload")
}

func TestImageUploadApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusBadRequest)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Invalid image"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	// Create a temp file
	tmpFile, _ := os.CreateTemp("", "test-*.png")
	tmpFile.WriteString("fake image data")
	tmpFile.Close()
	defer os.Remove(tmpFile.Name())

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "image", "upload", tmpFile.Name())

	require.Error(t, err)
}
```

### cmd/newsletters.go

```go
package cmd

import (
	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
)

var newslettersCmd = &cobra.Command{
	Use:   "newsletters",
	Short: "List newsletters",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		resp, err := client.ListNewsletters()
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(resp)
		}

		if len(resp.Newsletters) == 0 {
			println("No newsletters found")
			return nil
		}

		for _, n := range resp.Newsletters {
			printf("%s - %s (%s) [%s]\n", n.ID, n.Name, n.Slug, n.Status)
		}
		return nil
	},
}

var newsletterCmd = &cobra.Command{
	Use:   "newsletter <id>",
	Short: "Get a single newsletter",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		newsletter, err := client.GetNewsletter(args[0])
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(map[string]interface{}{"newsletters": []interface{}{newsletter}})
		}

		printf("ID:          %s\n", newsletter.ID)
		printf("Name:        %s\n", newsletter.Name)
		printf("Slug:        %s\n", newsletter.Slug)
		printf("Status:      %s\n", newsletter.Status)
		if newsletter.Description != "" {
			printf("Description: %s\n", newsletter.Description)
		}
		return nil
	},
}

func init() {
	newslettersCmd.Flags().Bool("json", false, "Output as JSON")
	newsletterCmd.Flags().Bool("json", false, "Output as JSON")

	rootCmd.AddCommand(newslettersCmd)
	rootCmd.AddCommand(newsletterCmd)
}
```

### cmd/newsletters_test.go

```go
package cmd

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestNewslettersCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "list newsletters default",
			args:    []string{"newsletters"},
			wantOut: []string{"nl-1", "Newsletter One", "newsletter-one", "[active]"},
			wantErr: false,
		},
		{
			name:    "list newsletters with json",
			args:    []string{"newsletters", "--json"},
			wantOut: []string{`"newsletters"`, `"id"`, `"name"`},
			wantErr: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestNewsletterCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "get newsletter by id",
			args:    []string{"newsletter", "newsletter-123"},
			wantOut: []string{"ID:", "newsletter-123", "Name:", "Test Newsletter", "Slug:", "test-newsletter", "Status:", "active", "Description:", "A test newsletter"},
			wantErr: false,
		},
		{
			name:    "get newsletter with json",
			args:    []string{"newsletter", "newsletter-123", "--json"},
			wantOut: []string{`"newsletters"`, `"id"`, `"newsletter-123"`},
			wantErr: false,
		},
		{
			name:    "get newsletter missing arg",
			args:    []string{"newsletter"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestNewslettersEmptyResponse(t *testing.T) {
	// Create a custom server that returns empty newsletters
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]interface{}{
			"newsletters": []interface{}{},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "newsletters")

	require.NoError(t, err)
	assert.Contains(t, stdout, "No newsletters found")
}

func TestNewslettersApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusInternalServerError)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Internal server error"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "newsletters")

	require.Error(t, err)
}
```

### cmd/pages.go

```go
package cmd

import (
	"bufio"
	"fmt"
	"os"
	"strings"

	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
	"github.com/visionik/libecto"
)

var pagesCmd = &cobra.Command{
	Use:   "pages",
	Short: "List pages",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		status, _ := cmd.Flags().GetString("status")
		limit, _ := cmd.Flags().GetInt("limit")
		asJSON, _ := cmd.Flags().GetBool("json")

		resp, err := client.ListPages(status, limit)
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(resp)
		}

		if len(resp.Pages) == 0 {
			println("No pages found")
			return nil
		}

		for _, p := range resp.Pages {
			printf("[%s] %s - %s (%s)\n", p.Status, p.ID, p.Title, p.Slug)
		}
		return nil
	},
}

var pageCmd = &cobra.Command{
	Use:   "page <id|slug>",
	Short: "Get a single page",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		page, err := client.GetPage(args[0])
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(map[string]interface{}{"pages": []interface{}{page}})
		}

		printf("ID:      %s\n", page.ID)
		printf("Title:   %s\n", page.Title)
		printf("Slug:    %s\n", page.Slug)
		printf("Status:  %s\n", page.Status)
		printf("Created: %s\n", page.CreatedAt)
		if page.PublishedAt != "" {
			printf("Published: %s\n", page.PublishedAt)
		}
		return nil
	},
}

var pageCreateCmd = &cobra.Command{
	Use:   "create",
	Short: "Create a new page",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		title, _ := cmd.Flags().GetString("title")
		status, _ := cmd.Flags().GetString("status")
		mdFile, _ := cmd.Flags().GetString("markdown-file")
		stdinFormat, _ := cmd.Flags().GetString("stdin-format")

		if title == "" {
			return fmt.Errorf("--title is required")
		}

		page := &libecto.Page{
			Title:  title,
			Status: status,
		}

		// Read content
		var content []byte
		if mdFile != "" {
			content, err = os.ReadFile(mdFile)
			if err != nil {
				return fmt.Errorf("reading markdown file: %w", err)
			}
		} else if stdinFormat == "markdown" {
			scanner := bufio.NewScanner(os.Stdin)
			var lines []string
			for scanner.Scan() {
				lines = append(lines, scanner.Text())
			}
			content = []byte(strings.Join(lines, "\n"))
		}

		if len(content) > 0 {
			page.HTML = libecto.MarkdownToHTML(content)
		}

		created, err := client.CreatePage(page)
		if err != nil {
			return err
		}

		printf("Created page: %s (%s)\n", created.ID, created.Slug)
		return nil
	},
}

var pageEditCmd = &cobra.Command{
	Use:   "edit <id|slug>",
	Short: "Edit a page",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		existing, err := client.GetPage(args[0])
		if err != nil {
			return err
		}

		update := &libecto.Page{
			UpdatedAt: existing.UpdatedAt,
		}

		if title, _ := cmd.Flags().GetString("title"); title != "" {
			update.Title = title
		}
		if status, _ := cmd.Flags().GetString("status"); status != "" {
			update.Status = status
		}
		if mdFile, _ := cmd.Flags().GetString("markdown-file"); mdFile != "" {
			content, err := os.ReadFile(mdFile)
			if err != nil {
				return fmt.Errorf("reading markdown file: %w", err)
			}
			update.HTML = libecto.MarkdownToHTML(content)
		}

		updated, err := client.UpdatePage(existing.ID, update)
		if err != nil {
			return err
		}

		printf("Updated page: %s\n", updated.ID)
		return nil
	},
}

var pageDeleteCmd = &cobra.Command{
	Use:   "delete <id|slug>",
	Short: "Delete a page",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		force, _ := cmd.Flags().GetBool("force")

		page, err := client.GetPage(args[0])
		if err != nil {
			return err
		}

		if !force {
			printf("Delete page %q (%s)? [y/N]: ", page.Title, page.ID)
			var answer string
			fmt.Scanln(&answer)
			if strings.ToLower(answer) != "y" {
				println("Cancelled")
				return nil
			}
		}

		if err := client.DeletePage(page.ID); err != nil {
			return err
		}

		printf("Deleted page: %s\n", page.ID)
		return nil
	},
}

var pagePublishCmd = &cobra.Command{
	Use:   "publish <id|slug>",
	Short: "Publish a page",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		updated, err := client.PublishPage(args[0])
		if err != nil {
			return err
		}

		printf("Published page: %s\n", updated.ID)
		return nil
	},
}

func init() {
	pagesCmd.Flags().String("status", "", "Filter by status (draft|published|all)")
	pagesCmd.Flags().Int("limit", 15, "Number of pages to return")
	pagesCmd.Flags().Bool("json", false, "Output as JSON")

	pageCmd.Flags().Bool("json", false, "Output as JSON")

	pageCreateCmd.Flags().String("title", "", "Page title (required)")
	pageCreateCmd.Flags().String("status", "draft", "Page status (draft|published)")
	pageCreateCmd.Flags().String("markdown-file", "", "Path to markdown file for content")
	pageCreateCmd.Flags().String("stdin-format", "", "Read content from stdin (markdown)")

	pageEditCmd.Flags().String("title", "", "New title")
	pageEditCmd.Flags().String("status", "", "New status")
	pageEditCmd.Flags().String("markdown-file", "", "Path to markdown file for new content")

	pageDeleteCmd.Flags().Bool("force", false, "Delete without confirmation")

	pageCmd.AddCommand(pageCreateCmd)
	pageCmd.AddCommand(pageEditCmd)
	pageCmd.AddCommand(pageDeleteCmd)
	pageCmd.AddCommand(pagePublishCmd)

	rootCmd.AddCommand(pagesCmd)
	rootCmd.AddCommand(pageCmd)
}
```

### cmd/pages_test.go

```go
package cmd

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestPagesCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "list pages default",
			args:    []string{"pages"},
			wantOut: []string{"[published]", "page-1", "Page One"},
			wantErr: false,
		},
		{
			name:    "list pages with json",
			args:    []string{"pages", "--json"},
			wantOut: []string{`"pages"`, `"id"`, `"title"`},
			wantErr: false,
		},
		{
			name:    "list pages with status filter",
			args:    []string{"pages", "--status", "draft"},
			wantOut: []string{"page-"},
			wantErr: false,
		},
		{
			name:    "list pages with limit",
			args:    []string{"pages", "--limit", "10"},
			wantOut: []string{"page-"},
			wantErr: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPageCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "get page by id",
			args:    []string{"page", "page-123"},
			wantOut: []string{"ID:", "page-123", "Title:", "Test Page"},
			wantErr: false,
		},
		{
			name:    "get page with json",
			args:    []string{"page", "page-123", "--json"},
			wantOut: []string{`"pages"`, `"id"`, `"page-123"`},
			wantErr: false,
		},
		{
			name:    "get page missing arg",
			args:    []string{"page"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPageCreateCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tmpDir := t.TempDir()
	mdFile := filepath.Join(tmpDir, "page.md")
	err := os.WriteFile(mdFile, []byte("# Page Content\n\nThis is page content."), 0644)
	require.NoError(t, err)

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
		errMsg  string
	}{
		{
			name:    "create page with title",
			args:    []string{"page", "create", "--title", "My New Page"},
			wantOut: []string{"Created page:", "new-page"},
			wantErr: false,
		},
		{
			name:    "create page with markdown file",
			args:    []string{"page", "create", "--title", "Markdown Page", "--markdown-file", mdFile},
			wantOut: []string{"Created page:"},
			wantErr: false,
		},
		{
			name:    "create page with status",
			args:    []string{"page", "create", "--title", "Draft Page", "--status", "draft"},
			wantOut: []string{"Created page:"},
			wantErr: false,
		},
		{
			name:    "create page missing title",
			args:    []string{"page", "create"},
			wantErr: true,
			errMsg:  "--title is required",
		},
		{
			name:    "create page with nonexistent markdown file",
			args:    []string{"page", "create", "--title", "Test", "--markdown-file", "/nonexistent/file.md"},
			wantErr: true,
			errMsg:  "reading markdown file",
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				if tt.errMsg != "" {
					assert.Contains(t, err.Error(), tt.errMsg)
				}
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPageEditCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tmpDir := t.TempDir()
	mdFile := filepath.Join(tmpDir, "update.md")
	err := os.WriteFile(mdFile, []byte("# Updated Page Content"), 0644)
	require.NoError(t, err)

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "edit page title",
			args:    []string{"page", "edit", "page-123", "--title", "New Title"},
			wantOut: []string{"Updated page:"},
			wantErr: false,
		},
		{
			name:    "edit page status",
			args:    []string{"page", "edit", "page-123", "--status", "published"},
			wantOut: []string{"Updated page:"},
			wantErr: false,
		},
		{
			name:    "edit page with markdown",
			args:    []string{"page", "edit", "page-123", "--markdown-file", mdFile},
			wantOut: []string{"Updated page:"},
			wantErr: false,
		},
		{
			name:    "edit page missing id",
			args:    []string{"page", "edit"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPageDeleteCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "delete page with force",
			args:    []string{"page", "delete", "page-123", "--force"},
			wantOut: []string{"Deleted page:", "page-123"},
			wantErr: false,
		},
		{
			name:    "delete missing id",
			args:    []string{"page", "delete"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPagePublishCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "publish page",
			args:    []string{"page", "publish", "page-123"},
			wantOut: []string{"Published page:"},
			wantErr: false,
		},
		{
			name:    "publish missing id",
			args:    []string{"page", "publish"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPagesEmptyResponse(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]interface{}{
			"pages": []interface{}{},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "pages")

	require.NoError(t, err)
	assert.Contains(t, stdout, "No pages found")
}

func TestPagesApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusInternalServerError)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Internal server error"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "pages")

	require.Error(t, err)
}

func TestPageGetApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusNotFound)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Page not found"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "page", "nonexistent")

	require.Error(t, err)
}
```

### cmd/posts.go

```go
package cmd

import (
	"bufio"
	"encoding/json"
	"fmt"
	"os"
	"strings"

	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
	"github.com/visionik/libecto"
)

var postsCmd = &cobra.Command{
	Use:   "posts",
	Short: "List posts",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		status, _ := cmd.Flags().GetString("status")
		limit, _ := cmd.Flags().GetInt("limit")
		asJSON, _ := cmd.Flags().GetBool("json")

		resp, err := client.ListPosts(status, limit)
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(resp)
		}

		if len(resp.Posts) == 0 {
			println("No posts found")
			return nil
		}

		for _, p := range resp.Posts {
			printf("[%s] %s - %s (%s)\n", p.Status, p.ID, p.Title, p.Slug)
		}
		return nil
	},
}

var postCmd = &cobra.Command{
	Use:   "post <id|slug>",
	Short: "Get a single post",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")
		showBody, _ := cmd.Flags().GetBool("body")

		post, err := client.GetPost(args[0])
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(map[string]interface{}{"posts": []interface{}{post}})
		}

		printf("ID:        %s\n", post.ID)
		printf("Title:     %s\n", post.Title)
		printf("Slug:      %s\n", post.Slug)
		printf("Status:    %s\n", post.Status)
		printf("Created:   %s\n", post.CreatedAt)
		if post.PublishedAt != "" {
			printf("Published: %s\n", post.PublishedAt)
		}
		if len(post.Tags) > 0 {
			var tagNames []string
			for _, t := range post.Tags {
				tagNames = append(tagNames, t.Name)
			}
			printf("Tags:      %s\n", strings.Join(tagNames, ", "))
		}
		if post.Excerpt != "" && !showBody {
			printf("\nExcerpt:\n%s\n", post.Excerpt)
		}
		if showBody && post.HTML != "" {
			printf("\nBody (HTML):\n%s\n", post.HTML)
		}
		return nil
	},
}

var postCreateCmd = &cobra.Command{
	Use:   "create",
	Short: "Create a new post",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		title, _ := cmd.Flags().GetString("title")
		status, _ := cmd.Flags().GetString("status")
		mdFile, _ := cmd.Flags().GetString("markdown-file")
		stdinFormat, _ := cmd.Flags().GetString("stdin-format")
		tagsStr, _ := cmd.Flags().GetString("tag")

		if title == "" {
			return fmt.Errorf("--title is required")
		}

		post := &libecto.Post{
			Title:  title,
			Status: status,
		}

		// Read content
		var content []byte
		if mdFile != "" {
			content, err = os.ReadFile(mdFile)
			if err != nil {
				return fmt.Errorf("reading markdown file: %w", err)
			}
		} else if stdinFormat == "markdown" {
			scanner := bufio.NewScanner(os.Stdin)
			var lines []string
			for scanner.Scan() {
				lines = append(lines, scanner.Text())
			}
			content = []byte(strings.Join(lines, "\n"))
		}

		if len(content) > 0 {
			post.HTML = libecto.MarkdownToHTML(content)
		}

		// Handle tags
		if tagsStr != "" {
			tagNames := strings.Split(tagsStr, ",")
			for _, name := range tagNames {
				post.Tags = append(post.Tags, libecto.Tag{Name: strings.TrimSpace(name)})
			}
		}

		created, err := client.CreatePost(post)
		if err != nil {
			return err
		}

		printf("Created post: %s (%s)\n", created.ID, created.Slug)
		return nil
	},
}

var postEditCmd = &cobra.Command{
	Use:   "edit <id|slug>",
	Short: "Edit a post",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		// First get the existing post
		existing, err := client.GetPost(args[0])
		if err != nil {
			return err
		}

		update := &libecto.Post{
			UpdatedAt: existing.UpdatedAt, // Required for conflict detection
		}

		if title, _ := cmd.Flags().GetString("title"); title != "" {
			update.Title = title
		}
		if status, _ := cmd.Flags().GetString("status"); status != "" {
			update.Status = status
		}
		if publishAt, _ := cmd.Flags().GetString("publish-at"); publishAt != "" {
			update.PublishedAt = publishAt
			update.Status = "scheduled"
		}
		if mdFile, _ := cmd.Flags().GetString("markdown-file"); mdFile != "" {
			content, err := os.ReadFile(mdFile)
			if err != nil {
				return fmt.Errorf("reading markdown file: %w", err)
			}
			update.HTML = libecto.MarkdownToHTML(content)
		}
		if featureImage, _ := cmd.Flags().GetString("feature-image"); featureImage != "" {
			update.FeatureImage = featureImage
		}

		updated, err := client.UpdatePost(existing.ID, update)
		if err != nil {
			return err
		}

		printf("Updated post: %s\n", updated.ID)
		return nil
	},
}

var postDeleteCmd = &cobra.Command{
	Use:   "delete <id|slug>",
	Short: "Delete a post",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		force, _ := cmd.Flags().GetBool("force")

		// Get post first to get ID and confirm
		post, err := client.GetPost(args[0])
		if err != nil {
			return err
		}

		if !force {
			printf("Delete post %q (%s)? [y/N]: ", post.Title, post.ID)
			var answer string
			fmt.Scanln(&answer)
			if strings.ToLower(answer) != "y" {
				println("Cancelled")
				return nil
			}
		}

		if err := client.DeletePost(post.ID); err != nil {
			return err
		}

		printf("Deleted post: %s\n", post.ID)
		return nil
	},
}

var postPublishCmd = &cobra.Command{
	Use:   "publish <id|slug>",
	Short: "Publish a post",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		updated, err := client.PublishPost(args[0])
		if err != nil {
			return err
		}

		printf("Published post: %s\n", updated.ID)
		return nil
	},
}

var postUnpublishCmd = &cobra.Command{
	Use:   "unpublish <id|slug>",
	Short: "Unpublish a post (set to draft)",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		updated, err := client.UnpublishPost(args[0])
		if err != nil {
			return err
		}

		printf("Unpublished post: %s\n", updated.ID)
		return nil
	},
}

var postScheduleCmd = &cobra.Command{
	Use:   "schedule <id|slug>",
	Short: "Schedule a post for publication",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		at, _ := cmd.Flags().GetString("at")

		if at == "" {
			return fmt.Errorf("--at is required (ISO8601 timestamp)")
		}

		updated, err := client.SchedulePost(args[0], at)
		if err != nil {
			return err
		}

		printf("Scheduled post %s for %s\n", updated.ID, at)
		return nil
	},
}

func outputJSON(v interface{}) error {
	enc := json.NewEncoder(output)
	enc.SetIndent("", "  ")
	return enc.Encode(v)
}

func init() {
	postsCmd.Flags().String("status", "", "Filter by status (draft|published|scheduled|all)")
	postsCmd.Flags().Int("limit", 15, "Number of posts to return")
	postsCmd.Flags().Bool("json", false, "Output as JSON")

	postCmd.Flags().Bool("json", false, "Output as JSON")
	postCmd.Flags().Bool("body", false, "Include full HTML body")

	postCreateCmd.Flags().String("title", "", "Post title (required)")
	postCreateCmd.Flags().String("status", "draft", "Post status (draft|published)")
	postCreateCmd.Flags().String("markdown-file", "", "Path to markdown file for content")
	postCreateCmd.Flags().String("stdin-format", "", "Read content from stdin (markdown)")
	postCreateCmd.Flags().String("tag", "", "Comma-separated tags")

	postEditCmd.Flags().String("title", "", "New title")
	postEditCmd.Flags().String("status", "", "New status")
	postEditCmd.Flags().String("markdown-file", "", "Path to markdown file for new content")
	postEditCmd.Flags().String("publish-at", "", "Schedule for publication (ISO8601)")
	postEditCmd.Flags().String("feature-image", "", "URL for the feature image")

	postDeleteCmd.Flags().Bool("force", false, "Delete without confirmation")

	postScheduleCmd.Flags().String("at", "", "Publication time (ISO8601)")

	postCmd.AddCommand(postCreateCmd)
	postCmd.AddCommand(postEditCmd)
	postCmd.AddCommand(postDeleteCmd)
	postCmd.AddCommand(postPublishCmd)
	postCmd.AddCommand(postUnpublishCmd)
	postCmd.AddCommand(postScheduleCmd)

	rootCmd.AddCommand(postsCmd)
	rootCmd.AddCommand(postCmd)
}
```

### cmd/posts_test.go

```go
package cmd

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)
func TestPostsCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "list posts default",
			args:    []string{"posts"},
			wantOut: []string{"[published]", "post-1", "Post One"},
			wantErr: false,
		},
		{
			name:    "list posts with json",
			args:    []string{"posts", "--json"},
			wantOut: []string{`"posts"`, `"id"`, `"title"`},
			wantErr: false,
		},
		{
			name:    "list posts with status filter",
			args:    []string{"posts", "--status", "draft"},
			wantOut: []string{"post-"},
			wantErr: false,
		},
		{
			name:    "list posts with limit",
			args:    []string{"posts", "--limit", "5"},
			wantOut: []string{"post-"},
			wantErr: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPostCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "get post by id",
			args:    []string{"post", "post-123"},
			wantOut: []string{"ID:", "post-123", "Title:", "Test Post"},
			wantErr: false,
		},
		{
			name:    "get post with json",
			args:    []string{"post", "post-123", "--json"},
			wantOut: []string{`"posts"`, `"id"`, `"post-123"`},
			wantErr: false,
		},
		{
			name:    "get post with body flag",
			args:    []string{"post", "post-123", "--body"},
			wantOut: []string{"Body (HTML):", "<p>Test content</p>"},
			wantErr: false,
		},
		{
			name:    "get post missing arg",
			args:    []string{"post"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPostCreateCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	// Create a temp markdown file for testing
	tmpDir := t.TempDir()
	mdFile := filepath.Join(tmpDir, "test.md")
	err := os.WriteFile(mdFile, []byte("# Test Content\n\nThis is test content."), 0644)
	require.NoError(t, err)

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
		errMsg  string
	}{
		{
			name:    "create post with title",
			args:    []string{"post", "create", "--title", "My New Post"},
			wantOut: []string{"Created post:", "new-post"},
			wantErr: false,
		},
		{
			name:    "create post with markdown file",
			args:    []string{"post", "create", "--title", "Markdown Post", "--markdown-file", mdFile},
			wantOut: []string{"Created post:"},
			wantErr: false,
		},
		{
			name:    "create post with status",
			args:    []string{"post", "create", "--title", "Draft Post", "--status", "draft"},
			wantOut: []string{"Created post:"},
			wantErr: false,
		},
		{
			name:    "create post with tags",
			args:    []string{"post", "create", "--title", "Tagged Post", "--tag", "news,featured"},
			wantOut: []string{"Created post:"},
			wantErr: false,
		},
		{
			name:    "create post missing title",
			args:    []string{"post", "create"},
			wantErr: true,
			errMsg:  "--title is required",
		},
		{
			name:    "create post with nonexistent markdown file",
			args:    []string{"post", "create", "--title", "Test", "--markdown-file", "/nonexistent/file.md"},
			wantErr: true,
			errMsg:  "reading markdown file",
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				if tt.errMsg != "" {
					assert.Contains(t, err.Error(), tt.errMsg)
				}
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPostEditCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tmpDir := t.TempDir()
	mdFile := filepath.Join(tmpDir, "update.md")
	err := os.WriteFile(mdFile, []byte("# Updated Content"), 0644)
	require.NoError(t, err)

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "edit post title",
			args:    []string{"post", "edit", "post-123", "--title", "New Title"},
			wantOut: []string{"Updated post:"},
			wantErr: false,
		},
		{
			name:    "edit post status",
			args:    []string{"post", "edit", "post-123", "--status", "published"},
			wantOut: []string{"Updated post:"},
			wantErr: false,
		},
		{
			name:    "edit post with markdown",
			args:    []string{"post", "edit", "post-123", "--markdown-file", mdFile},
			wantOut: []string{"Updated post:"},
			wantErr: false,
		},
		{
			name:    "edit post with publish-at",
			args:    []string{"post", "edit", "post-123", "--publish-at", "2024-12-01T00:00:00Z"},
			wantOut: []string{"Updated post:"},
			wantErr: false,
		},
		{
			name:    "edit post missing id",
			args:    []string{"post", "edit"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPostDeleteCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "delete post with force",
			args:    []string{"post", "delete", "post-123", "--force"},
			wantOut: []string{"Deleted post:", "post-123"},
			wantErr: false,
		},
		{
			name:    "delete missing id",
			args:    []string{"post", "delete"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPostPublishCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "publish post",
			args:    []string{"post", "publish", "post-123"},
			wantOut: []string{"Published post:"},
			wantErr: false,
		},
		{
			name:    "publish missing id",
			args:    []string{"post", "publish"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPostUnpublishCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "unpublish post",
			args:    []string{"post", "unpublish", "post-123"},
			wantOut: []string{"Unpublished post:"},
			wantErr: false,
		},
		{
			name:    "unpublish missing id",
			args:    []string{"post", "unpublish"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPostScheduleCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
		errMsg  string
	}{
		{
			name:    "schedule post",
			args:    []string{"post", "schedule", "post-123", "--at", "2024-12-01T12:00:00Z"},
			wantOut: []string{"Scheduled post", "2024-12-01T12:00:00Z"},
			wantErr: false,
		},
		{
			name:    "schedule missing at flag",
			args:    []string{"post", "schedule", "post-123"},
			wantErr: true,
			errMsg:  "--at is required",
		},
		{
			name:    "schedule missing id",
			args:    []string{"post", "schedule"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				if tt.errMsg != "" {
					assert.Contains(t, err.Error(), tt.errMsg)
				}
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestOutputJSON(t *testing.T) {
	tests := []struct {
		name  string
		input interface{}
	}{
		{
			name:  "map output",
			input: map[string]string{"key": "value"},
		},
		{
			name:  "slice output",
			input: []string{"a", "b", "c"},
		},
		{
			name:  "struct output",
			input: struct{ Name string }{Name: "test"},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			// outputJSON writes to os.Stdout, so we just verify no panic
			// In real tests, we capture stdout via command execution
			err := outputJSON(tt.input)
			assert.NoError(t, err)
		})
	}
}

func TestPostCreateWithStdin(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		stdin   string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "create post with stdin markdown",
			args:    []string{"post", "create", "--title", "Stdin Post", "--stdin-format", "markdown"},
			stdin:   "# Hello World\n\nThis is **bold** text.",
			wantOut: []string{"Created post:", "new-post-123"},
			wantErr: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdin := strings.NewReader(tt.stdin)
			stdout, _, err := executeCommandWithStdin(cmd, stdin, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestPostsEmptyResponse(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]interface{}{
			"posts": []interface{}{},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "posts")

	require.NoError(t, err)
	assert.Contains(t, stdout, "No posts found")
}

func TestTagsEmptyResponse(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]interface{}{
			"tags": []interface{}{},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "tags")

	require.NoError(t, err)
	assert.Contains(t, stdout, "No tags found")
}

func TestUsersEmptyResponse(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]interface{}{
			"users": []interface{}{},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "users")

	require.NoError(t, err)
	assert.Contains(t, stdout, "No users found")
}

func TestPostsApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusInternalServerError)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Internal server error"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "posts")

	require.Error(t, err)
	assert.Contains(t, err.Error(), "Internal server error")
}

func TestPostGetApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusNotFound)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Post not found"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "post", "nonexistent")

	require.Error(t, err)
	assert.Contains(t, err.Error(), "not found")
}

func TestPostCreateApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusBadRequest)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Validation failed"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "post", "create", "--title", "Test")

	require.Error(t, err)
	assert.Contains(t, err.Error(), "Validation failed")
}

func TestPostEditApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		if r.Method == "GET" {
			// First get the post
			json.NewEncoder(w).Encode(map[string]interface{}{
				"posts": []map[string]interface{}{{
					"id": "post-123",
					"title": "Test",
					"updated_at": "2024-01-01T00:00:00.000Z",
				}},
			})
		} else {
			w.WriteHeader(http.StatusBadRequest)
			json.NewEncoder(w).Encode(map[string]interface{}{
				"errors": []map[string]string{{"message": "Edit failed"}},
			})
		}
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "post", "edit", "post-123", "--title", "New Title")

	require.Error(t, err)
}

func TestPostDeleteApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		if r.Method == "GET" {
			json.NewEncoder(w).Encode(map[string]interface{}{
				"posts": []map[string]interface{}{{
					"id": "post-123",
					"title": "Test",
				}},
			})
		} else {
			w.WriteHeader(http.StatusForbidden)
			json.NewEncoder(w).Encode(map[string]interface{}{
				"errors": []map[string]string{{"message": "Delete forbidden"}},
			})
		}
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "post", "delete", "post-123", "--force")

	require.Error(t, err)
}
```

### cmd/root.go

```go
// Package cmd implements the ecto CLI commands for managing Ghost.io sites.
// It provides commands for authentication, content management, and site configuration.
package cmd

import (
	"fmt"
	"io"
	"os"

	"github.com/spf13/cobra"
)

var siteName string

// output is the writer for command output. It defaults to os.Stdout
// but can be overridden for testing.
var output io.Writer = os.Stdout

// SetOutput sets the writer for command output.
// This is primarily used for testing.
func SetOutput(w io.Writer) {
	output = w
}

// ResetOutput resets the output writer to os.Stdout.
func ResetOutput() {
	output = os.Stdout
}

// printf writes formatted output to the current output writer.
func printf(format string, a ...interface{}) {
	fmt.Fprintf(output, format, a...)
}

// println writes a line to the current output writer.
func println(a ...interface{}) {
	fmt.Fprintln(output, a...)
}

var aiHelp bool

var rootCmd = &cobra.Command{
	Use:   "ecto",
	Short: "CLI for Ghost.io Admin API",
	Long: `ecto is a command-line tool for managing Ghost.io sites.

Configure a site:
  ecto auth add mysite --url https://mysite.ghost.io --key your-admin-api-key

Then use commands like:
  ecto posts
  ecto post create --title "My Post" --markdown-file content.md
  ecto site`,
	Run: func(cmd *cobra.Command, args []string) {
		if aiHelp {
			printAIHelp()
			return
		}
		cmd.Help()
	},
}

func printAIHelp() {
	help := `# ecto - Ghost.io Admin API CLI

## Overview
ecto is a command-line tool for managing Ghost.io blogs via the Admin API.
It supports multi-site configuration, markdown-to-HTML conversion, and JSON output for scripting.

## Authentication
Ghost Admin API uses JWT authentication with keys in format: {id}:{secret}
Get your key from Ghost Admin → Settings → Integrations → Add Custom Integration.

### Setup
ecto auth add <name> --url <ghost-url> --key <admin-api-key>
ecto auth list
ecto auth default <name>
ecto auth remove <name>

Environment variable overrides:
- GHOST_URL: Ghost site URL
- GHOST_ADMIN_KEY: Admin API key (id:secret format)
- GHOST_SITE: Site name from config

## Content Management

### Posts
ecto posts [--status draft|published|scheduled|all] [--limit N] [--json]
ecto post <id|slug> [--json] [--body]
ecto post create --title "Title" [--markdown-file file.md] [--stdin-format markdown] [--tag tag1,tag2] [--status draft|published]
ecto post edit <id|slug> [--title "New Title"] [--markdown-file file.md] [--status draft|published]
ecto post delete <id|slug> [--force]
ecto post publish <id|slug>
ecto post unpublish <id|slug>
ecto post schedule <id|slug> --at "2025-01-25T10:00:00Z"

### Pages
ecto pages [--status draft|published|all] [--limit N] [--json]
ecto page <id|slug> [--json] [--body]
ecto page create --title "Title" [--markdown-file file.md] [--status draft|published]
ecto page edit <id|slug> [--title "New Title"] [--markdown-file file.md]
ecto page delete <id|slug> [--force]
ecto page publish <id|slug>

### Tags
ecto tags [--json]
ecto tag <id|slug> [--json]
ecto tag create --name "Tag Name" [--description "desc"]
ecto tag edit <id|slug> [--name "New Name"] [--description "desc"]
ecto tag delete <id|slug> [--force]

### Images
ecto image upload <path> [--json]
Returns the uploaded image URL. Note: Ghost API does not support listing images.

## Site Information
ecto site [--json]
ecto settings [--json]
ecto users [--json]
ecto user <id|slug> [--json]
ecto newsletters [--json]
ecto newsletter <id> [--json]

## Webhooks
Note: Ghost API only supports create/delete, not listing webhooks.
ecto webhook create --event <event> --target-url <url> [--name "Hook Name"]
ecto webhook delete <id> [--force]

Webhook events: post.published, post.unpublished, post.added, post.deleted, page.published, etc.

## Multi-Site Usage
Use --site flag to specify which configured site to use:
ecto posts --site blog2
ecto post create --title "Test" --site staging

## Output Formats
All read commands support --json for machine-readable output:
ecto posts --json | jq '.posts[].title'

## Common Workflows

### Create and publish a post from markdown:
ecto post create --title "My Post" --markdown-file post.md --tag blog --status published

### Pipe content from stdin:
echo "# Hello World" | ecto post create --title "Quick Post" --stdin-format markdown

### Schedule a post:
ecto post create --title "Future Post" --markdown-file post.md
ecto post schedule future-post --at "2025-02-01T09:00:00Z"

### Batch operations with JSON:
for id in $(ecto posts --status draft --json | jq -r '.posts[].id'); do
  ecto post publish "$id"
done

## Configuration
Config file: ~/.config/ecto/config.json
{
  "default_site": "mysite",
  "sites": {
    "mysite": {
      "name": "mysite",
      "url": "https://mysite.ghost.io",
      "api_key": "id:secret"
    }
  }
}

## Error Handling
- Returns non-zero exit code on errors
- Error messages include API error details when available
- Use --force to skip confirmation prompts on destructive operations

## Limitations
- Ghost API does not support listing images or webhooks
- Member/subscription management not implemented (Admin API limitation)
- Read-only access to users (cannot create/modify via API)
`
	fmt.Fprint(output, help)
}

// Execute runs the root command and exits on error.
// This is the main entry point for the CLI.
func Execute() {
	if err := rootCmd.Execute(); err != nil {
		os.Exit(1)
	}
}

// RootCmd returns the root command for testing purposes.
func RootCmd() *cobra.Command {
	return rootCmd
}

func init() {
	rootCmd.PersistentFlags().StringVar(&siteName, "site", "", "site name to use (default: configured default)")
	rootCmd.PersistentFlags().BoolVar(&aiHelp, "ai-help", false, "show detailed help for LLM/AI agents")
}
```

### cmd/root_test.go

```go
package cmd

import (
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestRootCmd(t *testing.T) {
	tests := []struct {
		name    string
		args    []string
		wantOut []string
	}{
		{
			name:    "help",
			args:    []string{"--help"},
			wantOut: []string{"ecto", "command-line tool", "auth", "posts", "pages", "tags", "users", "site", "settings", "newsletters"},
		},
		{
			name:    "no args shows help",
			args:    []string{},
			wantOut: []string{"ecto", "command-line tool"},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestRootCmdSiteFlag(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	// Test that --site flag is propagated
	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "site", "--site", "testsite")
	// Should work (env vars take precedence in tests)
	require.NoError(t, err)
	assert.Contains(t, stdout, "Test Site")
}

func TestRootCmdReturnsCommand(t *testing.T) {
	cmd := RootCmd()
	require.NotNil(t, cmd)
	assert.Equal(t, "ecto", cmd.Use)
}

func TestExecute(t *testing.T) {
	// Test that Execute doesn't panic with help flag
	// We can't easily test os.Exit behavior, but we can verify the function exists
	// and the command structure is correct
	cmd := RootCmd()
	require.NotNil(t, cmd)

	// Verify all subcommands are registered
	subcommands := []string{"auth", "posts", "post", "pages", "page", "tags", "tag", "users", "user", "site", "settings", "newsletters", "newsletter", "webhook", "image"}
	for _, sub := range subcommands {
		found := false
		for _, c := range cmd.Commands() {
			if c.Use == sub || c.Name() == sub {
				found = true
				break
			}
		}
		assert.True(t, found, "subcommand %s should be registered", sub)
	}
}

func TestRootCmdLongDescription(t *testing.T) {
	cmd := RootCmd()
	assert.Contains(t, cmd.Long, "ecto is a command-line tool")
	assert.Contains(t, cmd.Long, "ecto auth add")
	assert.Contains(t, cmd.Long, "ecto posts")
}

func TestAIHelp(t *testing.T) {
	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "--ai-help")

	require.NoError(t, err)
	assert.Contains(t, stdout, "# ecto - Ghost.io Admin API CLI")
	assert.Contains(t, stdout, "## Authentication")
	assert.Contains(t, stdout, "## Content Management")
	assert.Contains(t, stdout, "## Common Workflows")
}
```

### cmd/site.go

```go
package cmd

import (
	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
)

var siteCmd = &cobra.Command{
	Use:   "site",
	Short: "Get site information",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		info, err := client.GetSite()
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(map[string]interface{}{"site": info})
		}

		printf("Title:       %s\n", info.Title)
		printf("Description: %s\n", info.Description)
		printf("URL:         %s\n", info.URL)
		printf("Version:     %s\n", info.Version)
		if info.Logo != "" {
			printf("Logo:        %s\n", info.Logo)
		}
		return nil
	},
}

var settingsCmd = &cobra.Command{
	Use:   "settings",
	Short: "Get site settings",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		settings, err := client.GetSettings()
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(settings)
		}

		for _, s := range settings.Settings {
			switch v := s.Value.(type) {
			case nil:
				printf("%s: \n", s.Key)
			case bool:
				printf("%s: %t\n", s.Key, v)
			case string:
				printf("%s: %s\n", s.Key, v)
			default:
				printf("%s: %v\n", s.Key, v)
			}
		}
		return nil
	},
}

func init() {
	siteCmd.Flags().Bool("json", false, "Output as JSON")
	settingsCmd.Flags().Bool("json", false, "Output as JSON")

	rootCmd.AddCommand(siteCmd)
	rootCmd.AddCommand(settingsCmd)
}
```

### cmd/site_test.go

```go
package cmd

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)
func TestSiteCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "get site info default",
			args:    []string{"site"},
			wantOut: []string{"Title:", "Test Site", "Description:", "A test Ghost site", "URL:", "https://test.ghost.io", "Version:", "5.0.0", "Logo:"},
			wantErr: false,
		},
		{
			name:    "get site info with json",
			args:    []string{"site", "--json"},
			wantOut: []string{`"site"`, `"title"`, `"Test Site"`},
			wantErr: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestSettingsCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "get settings default",
			args:    []string{"settings"},
			wantOut: []string{"title:", "Test Site", "description:", "active_timezone:", "UTC", "members_enabled:", "true"},
			wantErr: false,
		},
		{
			name:    "get settings with json",
			args:    []string{"settings", "--json"},
			wantOut: []string{`"settings"`, `"key"`, `"value"`},
			wantErr: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

// Test settings with null values to ensure proper handling
func TestSettingsNullValue(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "settings")
	require.NoError(t, err)
	
	// null_setting should be formatted with empty value
	assert.Contains(t, stdout, "null_setting:")
}

func TestSiteApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusInternalServerError)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Internal server error"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "site")

	require.Error(t, err)
}

func TestSettingsApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusInternalServerError)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Internal server error"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "settings")

	require.Error(t, err)
}
```

### cmd/tags.go

```go
package cmd

import (
	"fmt"
	"strings"

	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
	"github.com/visionik/libecto"
)

var tagsCmd = &cobra.Command{
	Use:   "tags",
	Short: "List tags",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		limit, _ := cmd.Flags().GetInt("limit")
		asJSON, _ := cmd.Flags().GetBool("json")

		resp, err := client.ListTags(limit)
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(resp)
		}

		if len(resp.Tags) == 0 {
			println("No tags found")
			return nil
		}

		for _, t := range resp.Tags {
			printf("%s - %s (%s)\n", t.ID, t.Name, t.Slug)
		}
		return nil
	},
}

var tagCmd = &cobra.Command{
	Use:   "tag <id|slug>",
	Short: "Get or manage a tag",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		tag, err := client.GetTag(args[0])
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(map[string]interface{}{"tags": []interface{}{tag}})
		}

		printf("ID:          %s\n", tag.ID)
		printf("Name:        %s\n", tag.Name)
		printf("Slug:        %s\n", tag.Slug)
		printf("Description: %s\n", tag.Description)
		return nil
	},
}

var tagCreateCmd = &cobra.Command{
	Use:   "create <name>",
	Short: "Create a new tag",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		slug, _ := cmd.Flags().GetString("slug")
		description, _ := cmd.Flags().GetString("description")

		tag := &libecto.Tag{
			Name:        args[0],
			Slug:        slug,
			Description: description,
		}

		created, err := client.CreateTag(tag)
		if err != nil {
			return err
		}

		printf("Created tag: %s (%s)\n", created.ID, created.Slug)
		return nil
	},
}

var tagEditCmd = &cobra.Command{
	Use:   "edit <id|slug>",
	Short: "Edit a tag",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		existing, err := client.GetTag(args[0])
		if err != nil {
			return err
		}

		update := &libecto.Tag{}

		if name, _ := cmd.Flags().GetString("name"); name != "" {
			update.Name = name
		}
		if description, _ := cmd.Flags().GetString("description"); description != "" {
			update.Description = description
		}

		updated, err := client.UpdateTag(existing.ID, update)
		if err != nil {
			return err
		}

		printf("Updated tag: %s\n", updated.ID)
		return nil
	},
}

var tagDeleteCmd = &cobra.Command{
	Use:   "delete <id|slug>",
	Short: "Delete a tag",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		force, _ := cmd.Flags().GetBool("force")

		tag, err := client.GetTag(args[0])
		if err != nil {
			return err
		}

		if !force {
			printf("Delete tag %q (%s)? [y/N]: ", tag.Name, tag.ID)
			var answer string
			fmt.Scanln(&answer)
			if strings.ToLower(answer) != "y" {
				println("Cancelled")
				return nil
			}
		}

		if err := client.DeleteTag(tag.ID); err != nil {
			return err
		}

		printf("Deleted tag: %s\n", tag.ID)
		return nil
	},
}

func init() {
	tagsCmd.Flags().Int("limit", 15, "Number of tags to return")
	tagsCmd.Flags().Bool("json", false, "Output as JSON")

	tagCmd.Flags().Bool("json", false, "Output as JSON")

	tagCreateCmd.Flags().String("slug", "", "Tag slug")
	tagCreateCmd.Flags().String("description", "", "Tag description")

	tagEditCmd.Flags().String("name", "", "New name")
	tagEditCmd.Flags().String("description", "", "New description")

	tagDeleteCmd.Flags().Bool("force", false, "Delete without confirmation")

	tagCmd.AddCommand(tagCreateCmd)
	tagCmd.AddCommand(tagEditCmd)
	tagCmd.AddCommand(tagDeleteCmd)

	rootCmd.AddCommand(tagsCmd)
	rootCmd.AddCommand(tagCmd)
}
```

### cmd/tags_test.go

```go
package cmd

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)
func TestTagsCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "list tags default",
			args:    []string{"tags"},
			wantOut: []string{"tag-1", "Tag One", "tag-one"},
			wantErr: false,
		},
		{
			name:    "list tags with json",
			args:    []string{"tags", "--json"},
			wantOut: []string{`"tags"`, `"id"`, `"name"`},
			wantErr: false,
		},
		{
			name:    "list tags with limit",
			args:    []string{"tags", "--limit", "5"},
			wantOut: []string{"tag-"},
			wantErr: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestTagCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "get tag by id",
			args:    []string{"tag", "tag-123"},
			wantOut: []string{"ID:", "tag-123", "Name:", "Test Tag", "Description:", "A test tag"},
			wantErr: false,
		},
		{
			name:    "get tag with json",
			args:    []string{"tag", "tag-123", "--json"},
			wantOut: []string{`"tags"`, `"id"`, `"tag-123"`},
			wantErr: false,
		},
		{
			name:    "get tag missing arg",
			args:    []string{"tag"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestTagCreateCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "create tag with name",
			args:    []string{"tag", "create", "New Tag"},
			wantOut: []string{"Created tag:", "new-tag"},
			wantErr: false,
		},
		{
			name:    "create tag with slug",
			args:    []string{"tag", "create", "My Tag", "--slug", "custom-slug"},
			wantOut: []string{"Created tag:"},
			wantErr: false,
		},
		{
			name:    "create tag with description",
			args:    []string{"tag", "create", "Described Tag", "--description", "This is a description"},
			wantOut: []string{"Created tag:"},
			wantErr: false,
		},
		{
			name:    "create tag missing name",
			args:    []string{"tag", "create"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestTagEditCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "edit tag name",
			args:    []string{"tag", "edit", "tag-123", "--name", "Updated Name"},
			wantOut: []string{"Updated tag:"},
			wantErr: false,
		},
		{
			name:    "edit tag description",
			args:    []string{"tag", "edit", "tag-123", "--description", "New description"},
			wantOut: []string{"Updated tag:"},
			wantErr: false,
		},
		{
			name:    "edit tag missing id",
			args:    []string{"tag", "edit"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestTagDeleteCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "delete tag with force",
			args:    []string{"tag", "delete", "tag-123", "--force"},
			wantOut: []string{"Deleted tag:", "tag-123"},
			wantErr: false,
		},
		{
			name:    "delete missing id",
			args:    []string{"tag", "delete"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestTagsEmptyResponseFromServer(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]interface{}{
			"tags": []interface{}{},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "tags")

	require.NoError(t, err)
	assert.Contains(t, stdout, "No tags found")
}

func TestTagsApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusInternalServerError)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Internal server error"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "tags")

	require.Error(t, err)
}

func TestTagGetApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusNotFound)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Tag not found"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "tag", "nonexistent")

	require.Error(t, err)
}
```

### cmd/testutil_test.go

```go
package cmd

import (
	"bytes"
	"encoding/json"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"strings"
	"testing"

	"github.com/spf13/cobra"
	"github.com/spf13/pflag"
	"github.com/visionik/libecto"
)

// mockGhostServer creates a test HTTP server that mocks the Ghost Admin API.
// It returns the server and a cleanup function.
func mockGhostServer(t *testing.T) (*httptest.Server, func()) {
	t.Helper()

	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		path := r.URL.Path

		// Remove /ghost/api/admin prefix
		apiPath := strings.TrimPrefix(path, "/ghost/api/admin")

		// Helper to check if path is exactly /resource/ (list endpoint)
		isListEndpoint := func(resource string) bool {
			return apiPath == "/"+resource+"/"
		}

		// Helper to check if path is /resource/<id>/ or /resource/slug/<slug>/ (single item)
		isSingleEndpoint := func(resource string) bool {
			prefix := "/" + resource + "/"
			return strings.HasPrefix(apiPath, prefix) && len(apiPath) > len(prefix)
		}

		switch {
		// Posts - list
		case isListEndpoint("posts") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"posts": []libecto.Post{
					{ID: "post-1", Title: "Post One", Slug: "post-one", Status: "published"},
					{ID: "post-2", Title: "Post Two", Slug: "post-two", Status: "draft"},
				},
			})
		// Posts - create
		case isListEndpoint("posts") && r.Method == http.MethodPost:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"posts": []libecto.Post{{
					ID:    "new-post-123",
					Title: "New Post",
					Slug:  "new-post",
				}},
			})
		// Posts - single GET
		case isSingleEndpoint("posts") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"posts": []libecto.Post{{
					ID:        "post-123",
					Title:     "Test Post",
					Slug:      "test-post",
					Status:    "published",
					CreatedAt: "2024-01-01T00:00:00.000Z",
					Excerpt:   "Test excerpt",
					HTML:      "<p>Test content</p>",
					Tags:      []libecto.Tag{{Name: "news"}},
				}},
			})
		// Posts - update
		case isSingleEndpoint("posts") && r.Method == http.MethodPut:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"posts": []libecto.Post{{
					ID:     "post-123",
					Title:  "Updated Post",
					Status: "published",
				}},
			})
		// Posts - delete
		case isSingleEndpoint("posts") && r.Method == http.MethodDelete:
			w.WriteHeader(http.StatusNoContent)

		// Pages - list
		case isListEndpoint("pages") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"pages": []libecto.Page{
					{ID: "page-1", Title: "Page One", Slug: "page-one", Status: "published"},
					{ID: "page-2", Title: "Page Two", Slug: "page-two", Status: "draft"},
				},
			})
		// Pages - create
		case isListEndpoint("pages") && r.Method == http.MethodPost:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"pages": []libecto.Page{{
					ID:    "new-page-123",
					Title: "New Page",
					Slug:  "new-page",
				}},
			})
		// Pages - single GET
		case isSingleEndpoint("pages") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"pages": []libecto.Page{{
					ID:        "page-123",
					Title:     "Test Page",
					Slug:      "test-page",
					Status:    "published",
					CreatedAt: "2024-01-01T00:00:00.000Z",
				}},
			})
		// Pages - update
		case isSingleEndpoint("pages") && r.Method == http.MethodPut:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"pages": []libecto.Page{{
					ID:     "page-123",
					Title:  "Updated Page",
					Status: "published",
				}},
			})
		// Pages - delete
		case isSingleEndpoint("pages") && r.Method == http.MethodDelete:
			w.WriteHeader(http.StatusNoContent)

		// Tags - list
		case isListEndpoint("tags") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"tags": []libecto.Tag{
					{ID: "tag-1", Name: "Tag One", Slug: "tag-one"},
					{ID: "tag-2", Name: "Tag Two", Slug: "tag-two"},
				},
			})
		// Tags - create
		case isListEndpoint("tags") && r.Method == http.MethodPost:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"tags": []libecto.Tag{{
					ID:   "new-tag-123",
					Name: "New Tag",
					Slug: "new-tag",
				}},
			})
		// Tags - single GET
		case isSingleEndpoint("tags") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"tags": []libecto.Tag{{
					ID:          "tag-123",
					Name:        "Test Tag",
					Slug:        "test-tag",
					Description: "A test tag",
				}},
			})
		// Tags - update
		case isSingleEndpoint("tags") && r.Method == http.MethodPut:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"tags": []libecto.Tag{{
					ID:   "tag-123",
					Name: "Updated Tag",
				}},
			})
		// Tags - delete
		case isSingleEndpoint("tags") && r.Method == http.MethodDelete:
			w.WriteHeader(http.StatusNoContent)

		// Users - list
		case isListEndpoint("users") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"users": []libecto.Author{
					{ID: "user-1", Name: "User One", Slug: "user-one"},
					{ID: "user-2", Name: "User Two", Slug: "user-two"},
				},
			})
		// Users - single GET
		case isSingleEndpoint("users") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"users": []libecto.Author{{
					ID:    "user-123",
					Name:  "Test User",
					Slug:  "test-user",
					Email: "test@example.com",
					Bio:   "A test user",
				}},
			})

		// Site
		case apiPath == "/site/":
			json.NewEncoder(w).Encode(map[string]interface{}{
				"site": libecto.Site{
					Title:       "Test Site",
					Description: "A test Ghost site",
					URL:         "https://test.ghost.io",
					Version:     "5.0.0",
					Logo:        "https://test.ghost.io/logo.png",
				},
			})

		// Settings
		case apiPath == "/settings/":
			json.NewEncoder(w).Encode(map[string]interface{}{
				"settings": []libecto.Setting{
					{Key: "title", Value: "Test Site"},
					{Key: "description", Value: "A test description"},
					{Key: "active_timezone", Value: "UTC"},
					{Key: "members_enabled", Value: true},
					{Key: "null_setting", Value: nil},
				},
			})

		// Newsletters - list
		case isListEndpoint("newsletters") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"newsletters": []libecto.Newsletter{
					{ID: "nl-1", Name: "Newsletter One", Slug: "newsletter-one", Status: "active"},
					{ID: "nl-2", Name: "Newsletter Two", Slug: "newsletter-two", Status: "archived"},
				},
			})
		// Newsletters - single GET
		case isSingleEndpoint("newsletters") && r.Method == http.MethodGet:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"newsletters": []libecto.Newsletter{{
					ID:          "newsletter-123",
					Name:        "Test Newsletter",
					Slug:        "test-newsletter",
					Status:      "active",
					Description: "A test newsletter",
				}},
			})

		// Webhooks - create
		case isListEndpoint("webhooks") && r.Method == http.MethodPost:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"webhooks": []libecto.Webhook{{
					ID:        "webhook-123",
					Event:     "post.published",
					TargetURL: "https://example.com/hook",
				}},
			})
		// Webhooks - delete
		case isSingleEndpoint("webhooks") && r.Method == http.MethodDelete:
			w.WriteHeader(http.StatusNoContent)

		// Images - upload
		case apiPath == "/images/upload/" && r.Method == http.MethodPost:
			json.NewEncoder(w).Encode(map[string]interface{}{
				"images": []libecto.Image{{
					URL: "https://test.ghost.io/images/uploaded.png",
					Ref: "uploaded.png",
				}},
			})

		default:
			w.WriteHeader(http.StatusNotFound)
			json.NewEncoder(w).Encode(map[string]interface{}{
				"errors": []map[string]string{{"message": "Not found: " + apiPath}},
			})
		}
	})

	server := httptest.NewServer(handler)

	// Save original env vars
	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")

	// Set test env vars - use a valid hex secret (32 hex chars = 16 bytes)
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")

	cleanup := func() {
		server.Close()
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}

	return server, cleanup
}

// executeCommand executes a cobra command and captures output.
func executeCommand(root *cobra.Command, args ...string) (stdout string, stderr string, err error) {
	stdoutBuf := new(bytes.Buffer)
	stderrBuf := new(bytes.Buffer)

	// Capture both cobra output and our custom output
	SetOutput(stdoutBuf)
	defer ResetOutput()

	root.SetOut(stdoutBuf)
	root.SetErr(stderrBuf)
	root.SetArgs(args)

	err = root.Execute()

	return stdoutBuf.String(), stderrBuf.String(), err
}

// executeCommandWithStdin executes a command with custom stdin.
func executeCommandWithStdin(root *cobra.Command, stdin io.Reader, args ...string) (stdout string, stderr string, err error) {
	stdoutBuf := new(bytes.Buffer)
	stderrBuf := new(bytes.Buffer)

	SetOutput(stdoutBuf)
	defer ResetOutput()

	root.SetOut(stdoutBuf)
	root.SetErr(stderrBuf)
	root.SetIn(stdin)
	root.SetArgs(args)

	err = root.Execute()

	return stdoutBuf.String(), stderrBuf.String(), err
}

// newTestRootCmd returns the root command for testing.
// It resets flags to avoid state pollution between tests.
func newTestRootCmd() *cobra.Command {
	cmd := RootCmd()
	resetFlags(cmd)
	return cmd
}

// resetFlags recursively resets all flags on a command and its children.
func resetFlags(cmd *cobra.Command) {
	cmd.Flags().VisitAll(func(f *pflag.Flag) {
		f.Changed = false
		if f.Value.Type() == "bool" {
			f.Value.Set("false")
		} else if f.Value.Type() == "string" {
			f.Value.Set(f.DefValue)
		} else if f.Value.Type() == "int" {
			f.Value.Set(f.DefValue)
		}
	})
	for _, child := range cmd.Commands() {
		resetFlags(child)
	}
}
```

### cmd/users.go

```go
package cmd

import (
	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
)

var usersCmd = &cobra.Command{
	Use:   "users",
	Short: "List users",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		resp, err := client.ListUsers()
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(resp)
		}

		if len(resp.Users) == 0 {
			println("No users found")
			return nil
		}

		for _, u := range resp.Users {
			printf("%s - %s (%s)\n", u.ID, u.Name, u.Slug)
		}
		return nil
	},
}

var userCmd = &cobra.Command{
	Use:   "user <id|slug>",
	Short: "Get a single user",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		asJSON, _ := cmd.Flags().GetBool("json")

		user, err := client.GetUser(args[0])
		if err != nil {
			return err
		}

		if asJSON {
			return outputJSON(map[string]interface{}{"users": []interface{}{user}})
		}

		printf("ID:    %s\n", user.ID)
		printf("Name:  %s\n", user.Name)
		printf("Slug:  %s\n", user.Slug)
		printf("Email: %s\n", user.Email)
		if user.Bio != "" {
			printf("Bio:   %s\n", user.Bio)
		}
		return nil
	},
}

func init() {
	usersCmd.Flags().Bool("json", false, "Output as JSON")
	userCmd.Flags().Bool("json", false, "Output as JSON")

	rootCmd.AddCommand(usersCmd)
	rootCmd.AddCommand(userCmd)
}
```

### cmd/users_test.go

```go
package cmd

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)
func TestUsersCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "list users default",
			args:    []string{"users"},
			wantOut: []string{"user-1", "User One", "user-one"},
			wantErr: false,
		},
		{
			name:    "list users with json",
			args:    []string{"users", "--json"},
			wantOut: []string{`"users"`, `"id"`, `"name"`},
			wantErr: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestUserCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "get user by id",
			args:    []string{"user", "user-123"},
			wantOut: []string{"ID:", "user-123", "Name:", "Test User", "Email:", "test@example.com", "Bio:", "A test user"},
			wantErr: false,
		},
		{
			name:    "get user with json",
			args:    []string{"user", "user-123", "--json"},
			wantOut: []string{`"users"`, `"id"`, `"user-123"`},
			wantErr: false,
		},
		{
			name:    "get user missing arg",
			args:    []string{"user"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestUsersEmptyResponseFromServer(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]interface{}{
			"users": []interface{}{},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "users")

	require.NoError(t, err)
	assert.Contains(t, stdout, "No users found")
}

func TestUsersApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusInternalServerError)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Internal server error"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "users")

	require.Error(t, err)
}
```

### cmd/webhooks.go

```go
package cmd

import (
	"fmt"
	"strings"

	"github.com/spf13/cobra"
	"github.com/visionik/ecto/internal/config"
	"github.com/visionik/libecto"
)

var webhookCmd = &cobra.Command{
	Use:   "webhook",
	Short: "Manage webhooks (create/delete only - Ghost API doesn't support listing)",
}

var webhookCreateCmd = &cobra.Command{
	Use:   "create",
	Short: "Create a new webhook",
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		event, _ := cmd.Flags().GetString("event")
		targetURL, _ := cmd.Flags().GetString("target-url")
		name, _ := cmd.Flags().GetString("name")

		if event == "" || targetURL == "" {
			return fmt.Errorf("--event and --target-url are required")
		}

		webhook := &libecto.Webhook{
			Event:     event,
			TargetURL: targetURL,
			Name:      name,
		}

		created, err := client.CreateWebhook(webhook)
		if err != nil {
			return err
		}

		printf("Created webhook: %s (%s -> %s)\n", created.ID, created.Event, created.TargetURL)
		return nil
	},
}

var webhookDeleteCmd = &cobra.Command{
	Use:   "delete <id>",
	Short: "Delete a webhook",
	Args:  cobra.ExactArgs(1),
	RunE: func(cmd *cobra.Command, args []string) error {
		client, err := config.GetActiveClient(siteName)
		if err != nil {
			return err
		}

		force, _ := cmd.Flags().GetBool("force")

		if !force {
			printf("Delete webhook %s? [y/N]: ", args[0])
			var answer string
			fmt.Scanln(&answer)
			if strings.ToLower(answer) != "y" {
				println("Cancelled")
				return nil
			}
		}

		if err := client.DeleteWebhook(args[0]); err != nil {
			return err
		}

		printf("Deleted webhook: %s\n", args[0])
		return nil
	},
}

func init() {
	webhookCreateCmd.Flags().String("event", "", "Webhook event (e.g., post.published)")
	webhookCreateCmd.Flags().String("target-url", "", "Target URL for webhook")
	webhookCreateCmd.Flags().String("name", "", "Webhook name (optional)")

	webhookDeleteCmd.Flags().Bool("force", false, "Delete without confirmation")

	webhookCmd.AddCommand(webhookCreateCmd)
	webhookCmd.AddCommand(webhookDeleteCmd)

	rootCmd.AddCommand(webhookCmd)
}
```

### cmd/webhooks_test.go

```go
package cmd

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)
func TestWebhookCreateCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
		errMsg  string
	}{
		{
			name:    "create webhook",
			args:    []string{"webhook", "create", "--event", "post.published", "--target-url", "https://example.com/hook"},
			wantOut: []string{"Created webhook:", "webhook-123", "post.published", "https://example.com/hook"},
			wantErr: false,
		},
		{
			name:    "create webhook with name",
			args:    []string{"webhook", "create", "--event", "post.published", "--target-url", "https://example.com/hook", "--name", "My Webhook"},
			wantOut: []string{"Created webhook:"},
			wantErr: false,
		},
		{
			name:    "create webhook missing event",
			args:    []string{"webhook", "create", "--target-url", "https://example.com/hook"},
			wantErr: true,
			errMsg:  "--event and --target-url are required",
		},
		{
			name:    "create webhook missing target-url",
			args:    []string{"webhook", "create", "--event", "post.published"},
			wantErr: true,
			errMsg:  "--event and --target-url are required",
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				if tt.errMsg != "" {
					assert.Contains(t, err.Error(), tt.errMsg)
				}
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

func TestWebhookDeleteCmd(t *testing.T) {
	_, cleanup := mockGhostServer(t)
	defer cleanup()

	tests := []struct {
		name    string
		args    []string
		wantOut []string
		wantErr bool
	}{
		{
			name:    "delete webhook with force",
			args:    []string{"webhook", "delete", "webhook-123", "--force"},
			wantOut: []string{"Deleted webhook:", "webhook-123"},
			wantErr: false,
		},
		{
			name:    "delete missing id",
			args:    []string{"webhook", "delete"},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			cmd := newTestRootCmd()
			stdout, _, err := executeCommand(cmd, tt.args...)

			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			for _, want := range tt.wantOut {
				assert.Contains(t, stdout, want)
			}
		})
	}
}

// Test webhook parent command
func TestWebhookCmd(t *testing.T) {
	cmd := newTestRootCmd()
	stdout, _, err := executeCommand(cmd, "webhook", "--help")
	require.NoError(t, err)
	assert.Contains(t, stdout, "Manage webhooks")
	assert.Contains(t, stdout, "create")
	assert.Contains(t, stdout, "delete")
}

func TestWebhookCreateApiError(t *testing.T) {
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusBadRequest)
		json.NewEncoder(w).Encode(map[string]interface{}{
			"errors": []map[string]string{{"message": "Invalid webhook"}},
		})
	})
	server := httptest.NewServer(handler)
	defer server.Close()

	origURL := os.Getenv("GHOST_URL")
	origKey := os.Getenv("GHOST_ADMIN_KEY")
	os.Setenv("GHOST_URL", server.URL)
	os.Setenv("GHOST_ADMIN_KEY", "testid:0123456789abcdef0123456789abcdef")
	defer func() {
		os.Setenv("GHOST_URL", origURL)
		os.Setenv("GHOST_ADMIN_KEY", origKey)
	}()

	cmd := newTestRootCmd()
	_, _, err := executeCommand(cmd, "webhook", "create", "--event", "post.published", "--target-url", "https://example.com")

	require.Error(t, err)
}
```

### internal/config/config.go

```go
// Package config provides configuration management for the ecto CLI.
// It handles loading, saving, and managing Ghost site configurations.
package config

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"

	"github.com/visionik/libecto"
)

// Site represents a configured Ghost site with connection details.
type Site struct {
	// Name is the friendly identifier for this site.
	Name string `json:"name"`
	// URL is the Ghost site URL (e.g., "https://mysite.ghost.io").
	URL string `json:"url"`
	// APIKey is the Admin API key in "id:secret" format.
	APIKey string `json:"api_key"`
}

// Config holds all configured sites and the default site name.
type Config struct {
	// DefaultSite is the name of the site to use when none is specified.
	DefaultSite string `json:"default_site"`
	// Sites maps site names to their configurations.
	Sites map[string]Site `json:"sites"`
}

// ConfigPath returns the path to the config file.
// It respects XDG_CONFIG_HOME if set, otherwise uses ~/.config/ecto/config.json.
func ConfigPath() string {
	if xdg := os.Getenv("XDG_CONFIG_HOME"); xdg != "" {
		return filepath.Join(xdg, "ecto", "config.json")
	}
	home, _ := os.UserHomeDir()
	return filepath.Join(home, ".config", "ecto", "config.json")
}

// Load reads the config file and returns the configuration.
// If the file doesn't exist, it returns an empty configuration.
func Load() (*Config, error) {
	path := ConfigPath()
	data, err := os.ReadFile(path)
	if os.IsNotExist(err) {
		return &Config{Sites: make(map[string]Site)}, nil
	}
	if err != nil {
		return nil, err
	}

	var cfg Config
	if err := json.Unmarshal(data, &cfg); err != nil {
		return nil, err
	}
	if cfg.Sites == nil {
		cfg.Sites = make(map[string]Site)
	}
	return &cfg, nil
}

// LoadFromPath reads a config file from a specific path.
// This is useful for testing with custom config locations.
func LoadFromPath(path string) (*Config, error) {
	data, err := os.ReadFile(path)
	if os.IsNotExist(err) {
		return &Config{Sites: make(map[string]Site)}, nil
	}
	if err != nil {
		return nil, err
	}

	var cfg Config
	if err := json.Unmarshal(data, &cfg); err != nil {
		return nil, err
	}
	if cfg.Sites == nil {
		cfg.Sites = make(map[string]Site)
	}
	return &cfg, nil
}

// Save writes the config to the config file.
// It creates parent directories if they don't exist.
func (c *Config) Save() error {
	path := ConfigPath()
	return c.SaveToPath(path)
}

// SaveToPath writes the config to a specific path.
// This is useful for testing with custom config locations.
func (c *Config) SaveToPath(path string) error {
	if err := os.MkdirAll(filepath.Dir(path), 0755); err != nil {
		return err
	}

	data, err := json.MarshalIndent(c, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, data, 0600)
}

// AddSite adds a new site configuration.
// If this is the first site, it becomes the default.
func (c *Config) AddSite(name, url, apiKey string) error {
	c.Sites[name] = Site{Name: name, URL: url, APIKey: apiKey}
	if c.DefaultSite == "" {
		c.DefaultSite = name
	}
	return c.Save()
}

// AddSiteNoSave adds a site without saving the config.
// This is useful when making multiple changes before a single save.
func (c *Config) AddSiteNoSave(name, url, apiKey string) {
	c.Sites[name] = Site{Name: name, URL: url, APIKey: apiKey}
	if c.DefaultSite == "" {
		c.DefaultSite = name
	}
}

// RemoveSite removes a site configuration by name.
// If the removed site was the default, a new default is selected.
func (c *Config) RemoveSite(name string) error {
	delete(c.Sites, name)
	if c.DefaultSite == name {
		c.DefaultSite = ""
		for k := range c.Sites {
			c.DefaultSite = k
			break
		}
	}
	return c.Save()
}

// RemoveSiteNoSave removes a site without saving the config.
func (c *Config) RemoveSiteNoSave(name string) {
	delete(c.Sites, name)
	if c.DefaultSite == name {
		c.DefaultSite = ""
		for k := range c.Sites {
			c.DefaultSite = k
			break
		}
	}
}

// SetDefault sets the default site.
// It returns an error if the site doesn't exist.
func (c *Config) SetDefault(name string) error {
	if _, ok := c.Sites[name]; !ok {
		return fmt.Errorf("site %q not found", name)
	}
	c.DefaultSite = name
	return c.Save()
}

// SetDefaultNoSave sets the default site without saving.
func (c *Config) SetDefaultNoSave(name string) error {
	if _, ok := c.Sites[name]; !ok {
		return fmt.Errorf("site %q not found", name)
	}
	c.DefaultSite = name
	return nil
}

// GetSite returns a site by name.
// If name is empty, it returns the default site.
// It returns an error if no site is found.
func (c *Config) GetSite(name string) (*Site, error) {
	if name == "" {
		name = c.DefaultSite
	}
	if name == "" {
		return nil, fmt.Errorf("no site specified and no default set")
	}
	site, ok := c.Sites[name]
	if !ok {
		return nil, fmt.Errorf("site %q not found", name)
	}
	return &site, nil
}

// GetActiveClient returns a libecto.Client for the active site.
// It checks environment variables (GHOST_URL, GHOST_ADMIN_KEY) first,
// then falls back to config. GHOST_SITE can override the site name.
func GetActiveClient(siteName string) (*libecto.Client, error) {
	// Check environment variables first
	envURL := os.Getenv("GHOST_URL")
	envKey := os.Getenv("GHOST_ADMIN_KEY")
	envSite := os.Getenv("GHOST_SITE")

	if envURL != "" && envKey != "" {
		return libecto.NewClient(envURL, envKey), nil
	}

	// Use GHOST_SITE env var if set
	if siteName == "" && envSite != "" {
		siteName = envSite
	}

	cfg, err := Load()
	if err != nil {
		return nil, err
	}

	site, err := cfg.GetSite(siteName)
	if err != nil {
		return nil, err
	}

	return libecto.NewClient(site.URL, site.APIKey), nil
}

// GetActiveClientWithConfig returns a client using a pre-loaded config.
// This is useful for testing to avoid loading from the filesystem.
func GetActiveClientWithConfig(cfg *Config, siteName string) (*libecto.Client, error) {
	// Check environment variables first
	envURL := os.Getenv("GHOST_URL")
	envKey := os.Getenv("GHOST_ADMIN_KEY")
	envSite := os.Getenv("GHOST_SITE")

	if envURL != "" && envKey != "" {
		return libecto.NewClient(envURL, envKey), nil
	}

	// Use GHOST_SITE env var if set
	if siteName == "" && envSite != "" {
		siteName = envSite
	}

	site, err := cfg.GetSite(siteName)
	if err != nil {
		return nil, err
	}

	return libecto.NewClient(site.URL, site.APIKey), nil
}
```

### internal/config/config_test.go

```go
package config

import (
	"os"
	"path/filepath"
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func TestConfigPath(t *testing.T) {
	tests := []struct {
		name    string
		xdgHome string
		want    string
	}{
		{
			name:    "with XDG_CONFIG_HOME",
			xdgHome: "/custom/config",
			want:    "/custom/config/ecto/config.json",
		},
		{
			name:    "without XDG_CONFIG_HOME",
			xdgHome: "",
			want:    filepath.Join(os.Getenv("HOME"), ".config", "ecto", "config.json"),
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if tt.xdgHome != "" {
				oldXDG := os.Getenv("XDG_CONFIG_HOME")
				os.Setenv("XDG_CONFIG_HOME", tt.xdgHome)
				defer os.Setenv("XDG_CONFIG_HOME", oldXDG)
			} else {
				oldXDG := os.Getenv("XDG_CONFIG_HOME")
				os.Unsetenv("XDG_CONFIG_HOME")
				defer os.Setenv("XDG_CONFIG_HOME", oldXDG)
			}

			got := ConfigPath()
			if tt.xdgHome != "" {
				assert.Equal(t, tt.want, got)
			} else {
				assert.Contains(t, got, ".config/ecto/config.json")
			}
		})
	}
}

func TestLoadFromPath(t *testing.T) {
	tests := []struct {
		name    string
		setup   func(t *testing.T) string
		wantErr bool
		check   func(t *testing.T, cfg *Config)
	}{
		{
			name: "file not found returns empty config",
			setup: func(t *testing.T) string {
				return filepath.Join(t.TempDir(), "nonexistent.json")
			},
			check: func(t *testing.T, cfg *Config) {
				assert.NotNil(t, cfg)
				assert.Empty(t, cfg.Sites)
				assert.Empty(t, cfg.DefaultSite)
			},
		},
		{
			name: "valid config",
			setup: func(t *testing.T) string {
				dir := t.TempDir()
				path := filepath.Join(dir, "config.json")
				data := `{
					"default_site": "mysite",
					"sites": {
						"mysite": {
							"name": "mysite",
							"url": "https://example.ghost.io",
							"api_key": "abc123:def456"
						}
					}
				}`
				os.WriteFile(path, []byte(data), 0644)
				return path
			},
			check: func(t *testing.T, cfg *Config) {
				assert.Equal(t, "mysite", cfg.DefaultSite)
				assert.Len(t, cfg.Sites, 1)
				assert.Equal(t, "https://example.ghost.io", cfg.Sites["mysite"].URL)
			},
		},
		{
			name: "config with null sites",
			setup: func(t *testing.T) string {
				dir := t.TempDir()
				path := filepath.Join(dir, "config.json")
				data := `{"default_site": "test", "sites": null}`
				os.WriteFile(path, []byte(data), 0644)
				return path
			},
			check: func(t *testing.T, cfg *Config) {
				assert.NotNil(t, cfg.Sites)
				assert.Empty(t, cfg.Sites)
			},
		},
		{
			name: "invalid JSON",
			setup: func(t *testing.T) string {
				dir := t.TempDir()
				path := filepath.Join(dir, "config.json")
				os.WriteFile(path, []byte("invalid json"), 0644)
				return path
			},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			path := tt.setup(t)
			cfg, err := LoadFromPath(path)
			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)
			tt.check(t, cfg)
		})
	}
}

func TestConfig_SaveToPath(t *testing.T) {
	tests := []struct {
		name    string
		config  *Config
		wantErr bool
	}{
		{
			name: "save empty config",
			config: &Config{
				Sites: make(map[string]Site),
			},
		},
		{
			name: "save with sites",
			config: &Config{
				DefaultSite: "mysite",
				Sites: map[string]Site{
					"mysite": {
						Name:   "mysite",
						URL:    "https://example.ghost.io",
						APIKey: "key123:secret456",
					},
				},
			},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			dir := t.TempDir()
			path := filepath.Join(dir, "subdir", "config.json")

			err := tt.config.SaveToPath(path)
			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)

			// Verify file was created
			_, err = os.Stat(path)
			require.NoError(t, err)

			// Load and verify
			loaded, err := LoadFromPath(path)
			require.NoError(t, err)
			assert.Equal(t, tt.config.DefaultSite, loaded.DefaultSite)
			assert.Equal(t, len(tt.config.Sites), len(loaded.Sites))
		})
	}
}

func TestConfig_AddSiteNoSave(t *testing.T) {
	tests := []struct {
		name       string
		initial    *Config
		siteName   string
		url        string
		apiKey     string
		wantSites  int
		wantDefault string
	}{
		{
			name: "add first site becomes default",
			initial: &Config{
				Sites: make(map[string]Site),
			},
			siteName:    "site1",
			url:         "https://site1.ghost.io",
			apiKey:      "key:secret",
			wantSites:   1,
			wantDefault: "site1",
		},
		{
			name: "add second site keeps existing default",
			initial: &Config{
				DefaultSite: "site1",
				Sites: map[string]Site{
					"site1": {Name: "site1", URL: "https://site1.ghost.io", APIKey: "k1:s1"},
				},
			},
			siteName:    "site2",
			url:         "https://site2.ghost.io",
			apiKey:      "k2:s2",
			wantSites:   2,
			wantDefault: "site1",
		},
		{
			name: "update existing site",
			initial: &Config{
				DefaultSite: "site1",
				Sites: map[string]Site{
					"site1": {Name: "site1", URL: "https://old.ghost.io", APIKey: "old:key"},
				},
			},
			siteName:    "site1",
			url:         "https://new.ghost.io",
			apiKey:      "new:key",
			wantSites:   1,
			wantDefault: "site1",
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			tt.initial.AddSiteNoSave(tt.siteName, tt.url, tt.apiKey)

			assert.Len(t, tt.initial.Sites, tt.wantSites)
			assert.Equal(t, tt.wantDefault, tt.initial.DefaultSite)
			assert.Equal(t, tt.url, tt.initial.Sites[tt.siteName].URL)
			assert.Equal(t, tt.apiKey, tt.initial.Sites[tt.siteName].APIKey)
		})
	}
}

func TestConfig_RemoveSiteNoSave(t *testing.T) {
	tests := []struct {
		name        string
		initial     *Config
		removeName  string
		wantSites   int
		wantDefault string
	}{
		{
			name: "remove non-default site",
			initial: &Config{
				DefaultSite: "site1",
				Sites: map[string]Site{
					"site1": {Name: "site1"},
					"site2": {Name: "site2"},
				},
			},
			removeName:  "site2",
			wantSites:   1,
			wantDefault: "site1",
		},
		{
			name: "remove default site selects new default",
			initial: &Config{
				DefaultSite: "site1",
				Sites: map[string]Site{
					"site1": {Name: "site1"},
					"site2": {Name: "site2"},
				},
			},
			removeName:  "site1",
			wantSites:   1,
			wantDefault: "site2",
		},
		{
			name: "remove only site clears default",
			initial: &Config{
				DefaultSite: "site1",
				Sites: map[string]Site{
					"site1": {Name: "site1"},
				},
			},
			removeName:  "site1",
			wantSites:   0,
			wantDefault: "",
		},
		{
			name: "remove nonexistent site",
			initial: &Config{
				DefaultSite: "site1",
				Sites: map[string]Site{
					"site1": {Name: "site1"},
				},
			},
			removeName:  "nonexistent",
			wantSites:   1,
			wantDefault: "site1",
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			tt.initial.RemoveSiteNoSave(tt.removeName)

			assert.Len(t, tt.initial.Sites, tt.wantSites)
			if tt.wantDefault != "" {
				assert.Equal(t, tt.wantDefault, tt.initial.DefaultSite)
			} else {
				assert.Empty(t, tt.initial.DefaultSite)
			}
		})
	}
}

func TestConfig_SetDefaultNoSave(t *testing.T) {
	tests := []struct {
		name       string
		initial    *Config
		setDefault string
		wantErr    bool
	}{
		{
			name: "set existing site as default",
			initial: &Config{
				DefaultSite: "site1",
				Sites: map[string]Site{
					"site1": {Name: "site1"},
					"site2": {Name: "site2"},
				},
			},
			setDefault: "site2",
			wantErr:    false,
		},
		{
			name: "set nonexistent site as default",
			initial: &Config{
				Sites: map[string]Site{
					"site1": {Name: "site1"},
				},
			},
			setDefault: "nonexistent",
			wantErr:    true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			err := tt.initial.SetDefaultNoSave(tt.setDefault)
			if tt.wantErr {
				require.Error(t, err)
				assert.Contains(t, err.Error(), "not found")
				return
			}
			require.NoError(t, err)
			assert.Equal(t, tt.setDefault, tt.initial.DefaultSite)
		})
	}
}

func TestConfig_GetSite(t *testing.T) {
	tests := []struct {
		name     string
		config   *Config
		siteName string
		wantURL  string
		wantErr  bool
		errMsg   string
	}{
		{
			name: "get by name",
			config: &Config{
				Sites: map[string]Site{
					"mysite": {Name: "mysite", URL: "https://mysite.ghost.io"},
				},
			},
			siteName: "mysite",
			wantURL:  "https://mysite.ghost.io",
		},
		{
			name: "get default when name is empty",
			config: &Config{
				DefaultSite: "default",
				Sites: map[string]Site{
					"default": {Name: "default", URL: "https://default.ghost.io"},
				},
			},
			siteName: "",
			wantURL:  "https://default.ghost.io",
		},
		{
			name: "error when no site and no default",
			config: &Config{
				Sites: make(map[string]Site),
			},
			siteName: "",
			wantErr:  true,
			errMsg:   "no site specified and no default set",
		},
		{
			name: "error when site not found",
			config: &Config{
				Sites: map[string]Site{
					"other": {Name: "other"},
				},
			},
			siteName: "nonexistent",
			wantErr:  true,
			errMsg:   "not found",
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			site, err := tt.config.GetSite(tt.siteName)
			if tt.wantErr {
				require.Error(t, err)
				assert.Contains(t, err.Error(), tt.errMsg)
				return
			}
			require.NoError(t, err)
			assert.Equal(t, tt.wantURL, site.URL)
		})
	}
}

func TestGetActiveClientWithConfig(t *testing.T) {
	tests := []struct {
		name     string
		config   *Config
		siteName string
		envURL   string
		envKey   string
		envSite  string
		wantErr  bool
	}{
		{
			name: "use environment variables",
			config: &Config{
				Sites: make(map[string]Site),
			},
			envURL:   "https://env.ghost.io",
			envKey:   "envid:7365637265746b6579313233",
			wantErr:  false,
		},
		{
			name: "use config site",
			config: &Config{
				DefaultSite: "mysite",
				Sites: map[string]Site{
					"mysite": {
						Name:   "mysite",
						URL:    "https://config.ghost.io",
						APIKey: "configid:7365637265746b6579313233",
					},
				},
			},
			wantErr: false,
		},
		{
			name: "use GHOST_SITE env",
			config: &Config{
				DefaultSite: "default",
				Sites: map[string]Site{
					"default": {Name: "default", URL: "https://default.ghost.io", APIKey: "d:7365637265746b6579313233"},
					"envsite": {Name: "envsite", URL: "https://envsite.ghost.io", APIKey: "e:7365637265746b6579313233"},
				},
			},
			envSite: "envsite",
			wantErr: false,
		},
		{
			name: "error no site configured",
			config: &Config{
				Sites: make(map[string]Site),
			},
			wantErr: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			// Set up environment
			if tt.envURL != "" {
				oldURL := os.Getenv("GHOST_URL")
				os.Setenv("GHOST_URL", tt.envURL)
				defer os.Setenv("GHOST_URL", oldURL)
			} else {
				os.Unsetenv("GHOST_URL")
			}

			if tt.envKey != "" {
				oldKey := os.Getenv("GHOST_ADMIN_KEY")
				os.Setenv("GHOST_ADMIN_KEY", tt.envKey)
				defer os.Setenv("GHOST_ADMIN_KEY", oldKey)
			} else {
				os.Unsetenv("GHOST_ADMIN_KEY")
			}

			if tt.envSite != "" {
				oldSite := os.Getenv("GHOST_SITE")
				os.Setenv("GHOST_SITE", tt.envSite)
				defer os.Setenv("GHOST_SITE", oldSite)
			} else {
				os.Unsetenv("GHOST_SITE")
			}

			client, err := GetActiveClientWithConfig(tt.config, tt.siteName)
			if tt.wantErr {
				require.Error(t, err)
				return
			}
			require.NoError(t, err)
			assert.NotNil(t, client)
		})
	}
}

func TestSite_Structure(t *testing.T) {
	site := Site{
		Name:   "test",
		URL:    "https://test.ghost.io",
		APIKey: "abc:def",
	}

	assert.Equal(t, "test", site.Name)
	assert.Equal(t, "https://test.ghost.io", site.URL)
	assert.Equal(t, "abc:def", site.APIKey)
}

func TestConfig_Structure(t *testing.T) {
	cfg := &Config{
		DefaultSite: "main",
		Sites: map[string]Site{
			"main": {Name: "main", URL: "https://main.ghost.io", APIKey: "m:m"},
			"dev":  {Name: "dev", URL: "https://dev.ghost.io", APIKey: "d:d"},
		},
	}

	assert.Equal(t, "main", cfg.DefaultSite)
	assert.Len(t, cfg.Sites, 2)
	assert.Contains(t, cfg.Sites, "main")
	assert.Contains(t, cfg.Sites, "dev")
}

// Tests for functions that use ConfigPath()
func TestLoad(t *testing.T) {
	// Setup temp config directory
	tmpDir := t.TempDir()
	oldXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", oldXDG)

	t.Run("load nonexistent config", func(t *testing.T) {
		cfg, err := Load()
		require.NoError(t, err)
		assert.NotNil(t, cfg)
		assert.Empty(t, cfg.Sites)
	})

	t.Run("load existing config", func(t *testing.T) {
		// Create config file
		configDir := filepath.Join(tmpDir, "ecto")
		os.MkdirAll(configDir, 0755)
		configPath := filepath.Join(configDir, "config.json")
		data := `{"default_site": "test", "sites": {"test": {"name": "test", "url": "https://test.ghost.io", "api_key": "k:s"}}}`
		os.WriteFile(configPath, []byte(data), 0600)

		cfg, err := Load()
		require.NoError(t, err)
		assert.Equal(t, "test", cfg.DefaultSite)
		assert.Len(t, cfg.Sites, 1)
	})

	t.Run("load invalid json", func(t *testing.T) {
		configDir := filepath.Join(tmpDir, "ecto")
		configPath := filepath.Join(configDir, "config.json")
		os.WriteFile(configPath, []byte("invalid json"), 0600)

		_, err := Load()
		require.Error(t, err)
	})
}

func TestSave(t *testing.T) {
	tmpDir := t.TempDir()
	oldXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", oldXDG)

	cfg := &Config{
		DefaultSite: "mysite",
		Sites: map[string]Site{
			"mysite": {Name: "mysite", URL: "https://my.ghost.io", APIKey: "m:s"},
		},
	}

	err := cfg.Save()
	require.NoError(t, err)

	// Verify file was created
	configPath := filepath.Join(tmpDir, "ecto", "config.json")
	_, err = os.Stat(configPath)
	require.NoError(t, err)

	// Load and verify
	loaded, err := Load()
	require.NoError(t, err)
	assert.Equal(t, "mysite", loaded.DefaultSite)
}

func TestAddSite(t *testing.T) {
	tmpDir := t.TempDir()
	oldXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", oldXDG)

	cfg := &Config{Sites: make(map[string]Site)}
	err := cfg.AddSite("newsite", "https://new.ghost.io", "n:s")
	require.NoError(t, err)

	assert.Equal(t, "newsite", cfg.DefaultSite)
	assert.Contains(t, cfg.Sites, "newsite")

	// Verify it was saved
	loaded, err := Load()
	require.NoError(t, err)
	assert.Contains(t, loaded.Sites, "newsite")
}

func TestRemoveSite(t *testing.T) {
	tmpDir := t.TempDir()
	oldXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", oldXDG)

	cfg := &Config{
		DefaultSite: "site1",
		Sites: map[string]Site{
			"site1": {Name: "site1", URL: "https://s1.ghost.io", APIKey: "1:1"},
			"site2": {Name: "site2", URL: "https://s2.ghost.io", APIKey: "2:2"},
		},
	}
	// Save first
	err := cfg.Save()
	require.NoError(t, err)

	// Remove site
	err = cfg.RemoveSite("site1")
	require.NoError(t, err)

	assert.NotContains(t, cfg.Sites, "site1")
	assert.Equal(t, "site2", cfg.DefaultSite) // Should pick new default

	// Verify saved
	loaded, err := Load()
	require.NoError(t, err)
	assert.NotContains(t, loaded.Sites, "site1")
}

func TestSetDefault(t *testing.T) {
	tmpDir := t.TempDir()
	oldXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", oldXDG)

	cfg := &Config{
		DefaultSite: "site1",
		Sites: map[string]Site{
			"site1": {Name: "site1", URL: "https://s1.ghost.io", APIKey: "1:1"},
			"site2": {Name: "site2", URL: "https://s2.ghost.io", APIKey: "2:2"},
		},
	}
	err := cfg.Save()
	require.NoError(t, err)

	t.Run("set existing site as default", func(t *testing.T) {
		err := cfg.SetDefault("site2")
		require.NoError(t, err)
		assert.Equal(t, "site2", cfg.DefaultSite)

		// Verify saved
		loaded, err := Load()
		require.NoError(t, err)
		assert.Equal(t, "site2", loaded.DefaultSite)
	})

	t.Run("set nonexistent site as default", func(t *testing.T) {
		err := cfg.SetDefault("nonexistent")
		require.Error(t, err)
		assert.Contains(t, err.Error(), "not found")
	})
}

func TestGetActiveClient(t *testing.T) {
	tmpDir := t.TempDir()
	oldXDG := os.Getenv("XDG_CONFIG_HOME")
	os.Setenv("XDG_CONFIG_HOME", tmpDir)
	defer os.Setenv("XDG_CONFIG_HOME", oldXDG)

	// Clear env vars that might interfere
	oldURL := os.Getenv("GHOST_URL")
	oldKey := os.Getenv("GHOST_ADMIN_KEY")
	oldSite := os.Getenv("GHOST_SITE")
	defer func() {
		if oldURL != "" {
			os.Setenv("GHOST_URL", oldURL)
		}
		if oldKey != "" {
			os.Setenv("GHOST_ADMIN_KEY", oldKey)
		}
		if oldSite != "" {
			os.Setenv("GHOST_SITE", oldSite)
		}
	}()
	os.Unsetenv("GHOST_URL")
	os.Unsetenv("GHOST_ADMIN_KEY")
	os.Unsetenv("GHOST_SITE")

	t.Run("from env vars", func(t *testing.T) {
		os.Setenv("GHOST_URL", "https://env.ghost.io")
		os.Setenv("GHOST_ADMIN_KEY", "envid:0123456789abcdef0123456789abcdef")
		defer func() {
			os.Unsetenv("GHOST_URL")
			os.Unsetenv("GHOST_ADMIN_KEY")
		}()

		client, err := GetActiveClient("")
		require.NoError(t, err)
		assert.NotNil(t, client)
	})

	t.Run("from config", func(t *testing.T) {
		os.Unsetenv("GHOST_URL")
		os.Unsetenv("GHOST_ADMIN_KEY")

		// Create config
		cfg := &Config{
			DefaultSite: "mysite",
			Sites: map[string]Site{
				"mysite": {Name: "mysite", URL: "https://my.ghost.io", APIKey: "m:0123456789abcdef0123456789abcdef"},
			},
		}
		err := cfg.Save()
		require.NoError(t, err)

		client, err := GetActiveClient("")
		require.NoError(t, err)
		assert.NotNil(t, client)
	})

	t.Run("using GHOST_SITE env", func(t *testing.T) {
		os.Unsetenv("GHOST_URL")
		os.Unsetenv("GHOST_ADMIN_KEY")

		cfg := &Config{
			DefaultSite: "default",
			Sites: map[string]Site{
				"default": {Name: "default", URL: "https://default.ghost.io", APIKey: "d:0123456789abcdef0123456789abcdef"},
				"other":   {Name: "other", URL: "https://other.ghost.io", APIKey: "o:0123456789abcdef0123456789abcdef"},
			},
		}
		err := cfg.Save()
		require.NoError(t, err)

		os.Setenv("GHOST_SITE", "other")
		defer os.Unsetenv("GHOST_SITE")

		client, err := GetActiveClient("")
		require.NoError(t, err)
		assert.NotNil(t, client)
	})

	t.Run("no config no env", func(t *testing.T) {
		os.Unsetenv("GHOST_URL")
		os.Unsetenv("GHOST_ADMIN_KEY")
		os.Unsetenv("GHOST_SITE")

		// Clear config
		configPath := filepath.Join(tmpDir, "ecto", "config.json")
		os.Remove(configPath)

		_, err := GetActiveClient("")
		require.Error(t, err)
		assert.Contains(t, err.Error(), "no site specified")
	})

	t.Run("with site name", func(t *testing.T) {
		os.Unsetenv("GHOST_URL")
		os.Unsetenv("GHOST_ADMIN_KEY")

		cfg := &Config{
			DefaultSite: "default",
			Sites: map[string]Site{
				"default": {Name: "default", URL: "https://default.ghost.io", APIKey: "d:0123456789abcdef0123456789abcdef"},
				"other":   {Name: "other", URL: "https://other.ghost.io", APIKey: "o:0123456789abcdef0123456789abcdef"},
			},
		}
		err := cfg.Save()
		require.NoError(t, err)

		client, err := GetActiveClient("other")
		require.NoError(t, err)
		assert.NotNil(t, client)
	})
}

func TestSaveToPath_ErrorHandling(t *testing.T) {
	cfg := &Config{
		DefaultSite: "test",
		Sites: map[string]Site{
			"test": {Name: "test", URL: "https://test.ghost.io", APIKey: "t:s"},
		},
	}

	// Try to save to a directory that exists as a file
	tmpFile, err := os.CreateTemp("", "config-test")
	require.NoError(t, err)
	tmpFile.Close()
	defer os.Remove(tmpFile.Name())

	// Try to save config where the parent "directory" is actually a file
	invalidPath := filepath.Join(tmpFile.Name(), "config.json")
	err = cfg.SaveToPath(invalidPath)
	require.Error(t, err)
}

// Integration test for full workflow
func TestConfig_FullWorkflow(t *testing.T) {
	dir := t.TempDir()
	path := filepath.Join(dir, "config.json")

	// Create new config
	cfg := &Config{Sites: make(map[string]Site)}

	// Add first site (becomes default)
	cfg.AddSiteNoSave("production", "https://prod.ghost.io", "prod:7365637265746b6579313233")
	assert.Equal(t, "production", cfg.DefaultSite)

	// Add second site
	cfg.AddSiteNoSave("staging", "https://staging.ghost.io", "stage:7365637265746b6579313233")
	assert.Equal(t, "production", cfg.DefaultSite) // Still production

	// Change default
	err := cfg.SetDefaultNoSave("staging")
	require.NoError(t, err)
	assert.Equal(t, "staging", cfg.DefaultSite)

	// Save
	err = cfg.SaveToPath(path)
	require.NoError(t, err)

	// Load and verify
	loaded, err := LoadFromPath(path)
	require.NoError(t, err)
	assert.Equal(t, "staging", loaded.DefaultSite)
	assert.Len(t, loaded.Sites, 2)

	// Get site
	site, err := loaded.GetSite("")
	require.NoError(t, err)
	assert.Equal(t, "https://staging.ghost.io", site.URL)

	// Remove site
	loaded.RemoveSiteNoSave("staging")
	assert.Equal(t, "production", loaded.DefaultSite) // Changed to remaining site
}
```

### main.go

```go
package main

import "github.com/visionik/ecto/cmd"

func main() {
	cmd.Execute()
}
```

