---
name: gitlab-cli-skills
description: Comprehensive GitLab CLI (glab) command reference and workflows for all GitLab operations via terminal. Use when user mentions GitLab CLI, glab commands, GitLab automation, MR/issue management via CLI, CI/CD pipeline commands, repo operations, authentication setup, or any GitLab terminal operations. Routes to specialized sub-skills for auth, CI, MRs, issues, releases, repos, and 30+ other glab commands. Triggers on glab, GitLab CLI, GitLab commands, GitLab terminal, GitLab automation.
requirements:
  binaries:
    - glab
  binaries_optional:
    - cosign
  notes: |
    Requires GitLab authentication via 'glab auth login' (stores token in ~/.config/glab-cli/config.yml).
    Some features may access sensitive files: SSH keys (~/.ssh/id_rsa for DPoP), Docker config (~/.docker/config.json for registry auth).
    Review auth workflows and script contents before autonomous use.
---

# GitLab CLI Skills

Comprehensive GitLab CLI (glab) command reference and workflows.

## Quick start

```bash
# First time setup
glab auth login

# Common operations
glab mr create --fill              # Create MR from current branch
glab issue create                  # Create issue
glab ci view                       # View pipeline status
glab repo view --web              # Open repo in browser
```

## Skill organization

This skill routes to specialized sub-skills by GitLab domain:

**Core Workflows:**
- `glab-mr` - Merge requests: create, review, approve, merge
- `glab-issue` - Issues: create, list, update, close, comment
- `glab-ci` - CI/CD: pipelines, jobs, logs, artifacts
- `glab-repo` - Repositories: clone, create, fork, manage

**Project Management:**
- `glab-milestone` - Release planning and milestone tracking
- `glab-iteration` - Sprint/iteration management
- `glab-label` - Label management and organization
- `glab-release` - Software releases and versioning

**Authentication & Config:**
- `glab-auth` - Login, logout, Docker registry auth
- `glab-config` - CLI configuration and defaults
- `glab-ssh-key` - SSH key management
- `glab-gpg-key` - GPG keys for commit signing
- `glab-token` - Personal and project access tokens

**CI/CD Management:**
- `glab-job` - Individual job operations
- `glab-schedule` - Scheduled pipelines and cron jobs
- `glab-variable` - CI/CD variables and secrets
- `glab-securefile` - Secure files for pipelines
- `glab-runner-controller` - Runner controller and token management (EXPERIMENTAL, admin-only)

**Collaboration:**
- `glab-user` - User profiles and information
- `glab-snippet` - Code snippets (GitLab gists)
- `glab-incident` - Incident management

**Advanced:**
- `glab-api` - Direct REST API calls
- `glab-cluster` - Kubernetes cluster integration
- `glab-deploy-key` - Deploy keys for automation
- `glab-stack` - Stacked/dependent merge requests
- `glab-opentofu` - Terraform/OpenTofu state management

**Utilities:**
- `glab-alias` - Custom command aliases
- `glab-completion` - Shell autocompletion
- `glab-help` - Command help and documentation
- `glab-version` - Version information
- `glab-check-update` - Update checker
- `glab-changelog` - Changelog generation
- `glab-attestation` - Software supply chain security
- `glab-duo` - GitLab Duo AI assistant
- `glab-mcp` - Model Context Protocol server for AI assistant integration (EXPERIMENTAL)

## When to use glab vs web UI

**Use glab when:**
- Automating GitLab operations in scripts
- Working in terminal-centric workflows
- Batch operations (multiple MRs/issues)
- Integration with other CLI tools
- CI/CD pipeline workflows
- Faster navigation without browser context switching

**Use web UI when:**
- Complex diff review with inline comments
- Visual merge conflict resolution
- Configuring repo settings and permissions
- Advanced search/filtering across projects
- Reviewing security scanning results
- Managing group/instance-level settings

## Common workflows

### Daily development

```bash
# Start work on issue
glab issue view 123
git checkout -b 123-feature-name

# Create MR when ready
glab mr create --fill --draft

# Mark ready for review
glab mr update --ready

# Merge after approval
glab mr merge --when-pipeline-succeeds --remove-source-branch
```

### Code review

```bash
# List your review queue
glab mr list --reviewer=@me --state=opened

# Review an MR
glab mr checkout 456
glab mr diff
npm test

# Approve
glab mr approve 456
glab mr note 456 -m "LGTM! Nice work on the error handling."
```

### CI/CD debugging

```bash
# Check pipeline status
glab ci status

# View failed jobs
glab ci view

# Get job logs
glab ci trace <job-id>

# Retry failed job
glab ci retry <job-id>
```

## Decision Trees

### "Should I create an MR or work on an issue first?"

```
Need to track work?
├─ Yes → Create issue first (glab issue create)
│         Then: glab mr for <issue-id>
└─ No → Direct MR (glab mr create --fill)
```

**Use `glab issue create` + `glab mr for` when:**
- Work needs discussion/approval before coding
- Tracking feature requests or bugs
- Sprint planning and assignment
- Want issue to auto-close when MR merges

**Use `glab mr create` directly when:**
- Quick fixes or typos
- Working from existing issue
- Hotfixes or urgent changes

### "Which CI command should I use?"

```
What do you need?
├─ Overall pipeline status → glab ci status
├─ Visual pipeline view → glab ci view
├─ Specific job logs → glab ci trace <job-id>
├─ Download build artifacts → glab ci artifact <ref> <job-name>
├─ Validate config file → glab ci lint
├─ Trigger new run → glab ci run
└─ List all pipelines → glab ci list
```

**Quick reference:**
- Pipeline-level: `glab ci status`, `glab ci view`, `glab ci run`
- Job-level: `glab ci trace`, `glab job retry`, `glab job view`
- Artifacts: `glab ci artifact` (by pipeline) or job artifacts via `glab job`

### "Clone or fork?"

```
What's your relationship to the repo?
├─ You have write access → glab repo clone group/project
├─ Contributing to someone else's project:
│   ├─ One-time contribution → glab repo fork + work + MR
│   └─ Ongoing contributions → glab repo fork, then sync regularly
└─ Just reading/exploring → glab repo clone (or view --web)
```

**Fork when:**
- You don't have write access to the original repo
- Contributing to open source projects
- Experimenting without affecting the original
- Need your own copy for long-term work

**Clone when:**
- You're a project member with write access
- Working on organization/team repositories
- No need for a personal copy

### "Project vs group labels?"

```
Where should the label live?
├─ Used across multiple projects → glab label create --group <group>
└─ Specific to one project → glab label create (in project directory)
```

**Group-level labels:**
- Consistent labeling across organization
- Examples: priority::high, type::bug, status::blocked
- Managed centrally, inherited by projects

**Project-level labels:**
- Project-specific workflows
- Examples: needs-ux-review, deploy-to-staging
- Managed by project maintainers

## Related Skills

**MR and Issue workflows:**
- Start with `glab-issue` to create/track work
- Use `glab-mr` to create MR that closes issue
- Script: `scripts/create-mr-from-issue.sh` automates this

**CI/CD debugging:**
- Use `glab-ci` for pipeline-level operations
- Use `glab-job` for individual job operations
- Script: `scripts/ci-debug.sh` for quick failure diagnosis

**Repository operations:**
- Use `glab-repo` for repository management
- Use `glab-auth` for authentication setup
- Script: `scripts/sync-fork.sh` for fork synchronization

**Configuration:**
- Use `glab-auth` for initial authentication
- Use `glab-config` to set defaults and preferences
- Use `glab-alias` for custom shortcuts


## [Additional Markdown]

### README.md

```
   ____ _ _   _          _        ____ _     ___   ____  _    _ _ _     
  / ___(_) |_| |    __ _| |__    / ___| |   |_ _| / ___|| | _(_) | |___ 
 | |  _| | __| |   / _` | '_ \  | |   | |    | |  \___ \| |/ / | | / __|
 | |_| | | |_| |__| (_| | |_) | | |___| |___ | |   ___) |   <| | | \__ \
  \____|_|\__|_____\__,_|_.__/   \____|_____|___| |____/|_|\_\_|_|_|___/
                                                                        
```

# GitLab CLI Skills

A collection of skills for AI coding agents following the Agent Skills format. These skills enable AI agents to use the GitLab CLI (`glab`) effectively.

## Available Skills

### Available Skills

- [`glab-auth`](./glab-auth)
- [`glab-alias`](./glab-alias)
- [`glab-api`](./glab-api)
- [`glab-attestation`](./glab-attestation)
- [`glab-changelog`](./glab-changelog)
- [`glab-check-update`](./glab-check-update)
- [`glab-ci`](./glab-ci)
- [`glab-cluster`](./glab-cluster)
- [`glab-completion`](./glab-completion)
- [`glab-config`](./glab-config)
- [`glab-deploy-key`](./glab-deploy-key)
- [`glab-duo`](./glab-duo)
- [`glab-gpg-key`](./glab-gpg-key)
- [`glab-help`](./glab-help)
- [`glab-incident`](./glab-incident)
- [`glab-issue`](./glab-issue)
- [`glab-iteration`](./glab-iteration)
- [`glab-job`](./glab-job)
- [`glab-label`](./glab-label)
- [`glab-mcp`](./glab-mcp)
- [`glab-milestone`](./glab-milestone)
- [`glab-mr`](./glab-mr)
- [`glab-opentofu`](./glab-opentofu)
- [`glab-release`](./glab-release)
- [`glab-repo`](./glab-repo)
- [`glab-schedule`](./glab-schedule)
- [`glab-securefile`](./glab-securefile)
- [`glab-snippet`](./glab-snippet)
- [`glab-ssh-key`](./glab-ssh-key)
- [`glab-stack`](./glab-stack)
- [`glab-token`](./glab-token)
- [`glab-user`](./glab-user)
- [`glab-variable`](./glab-variable)
- [`glab-version`](./glab-version)

## Installation

```bash
npx skills add vince-winkintel/gitlab-cli-skills
```

## Usage

Skills are automatically activated when relevant tasks are detected. Example prompts:

- "Log into GitLab CLI"
- "Check glab auth status"
- "Configure GitLab Docker auth"

## Prerequisites

- GitLab CLI installed (`glab`)
- GitLab access token or browser auth

## Install glab (Homebrew)

```bash
brew install glab
```

## License

MIT

### glab-alias/SKILL.md

---
name: glab-alias
description: Create, list, and delete GitLab CLI command aliases and shortcuts. Use when creating custom glab commands, managing CLI shortcuts, or viewing existing aliases. Triggers on alias, shortcut, custom command, CLI alias.
---

# glab alias

## Overview

```

  Create, list, and delete aliases.                                                                                     
         
  USAGE  
         
    glab alias [command] [--flags]  
            
  COMMANDS  
            
    delete <alias name> [--flags]           Delete an alias.
    list [--flags]                          List the available aliases.
    set <alias name> '<command>' [--flags]  Set an alias for a longer command.
         
  FLAGS  
         
    -h --help                               Show help for this command.
```

## Quick start

```bash
glab alias --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-alias/references/commands.md

# glab alias help

> Help output captured from `glab alias --help`.

```

  Create, list, and delete aliases.                                                                                     
         
  USAGE  
         
    glab alias [command] [--flags]  
            
  COMMANDS  
            
    delete <alias name> [--flags]           Delete an alias.
    list [--flags]                          List the available aliases.
    set <alias name> '<command>' [--flags]  Set an alias for a longer command.
         
  FLAGS  
         
    -h --help                               Show help for this command.
```

## alias delete

```

  Delete an alias.                                                                                                      
         
  USAGE  
         
    glab alias delete <alias name> [--flags]  
         
  FLAGS  
         
    -h --help  Show help for this command.
```

## alias list

```

  List the available aliases.                                                                                           
         
  USAGE  
         
    glab alias list [--flags]  
         
  FLAGS  
         
    -h --help  Show help for this command.
```

## alias set

```

  Declare a word as an alias for a longer command.                                                                      
                                                                                                                        
  Your expansion might include arguments and flags. If your expansion                                                   
  includes positional placeholders such as `$1` or `$2`, any extra                                                      
  arguments that follow the invocation of an alias are inserted                                                         
  appropriately.                                                                                                        
                                                                                                                        
  Specify `--shell` in your alias to run it through `sh`, a shell                                                       
  converter. Shell conversion enables you to compose commands with `|`                                                  
  or redirect with `>`, with these caveats:                                                                             
                                                                                                                        
  - Any extra arguments following the alias are not passed to the                                                       
    expanded expression arguments by default.                                                                           
  - You must explicitly accept the arguments using `$1`, `$2`, and so on.                                               
  - Use `$@` to accept all arguments.                                                                                   
                                                                                                                        
  For Windows users only:                                                                                               
                                                                                                                        
  - On Windows, shell aliases are executed with `sh` as installed by                                                    
    Git For Windows. If you installed Git in some other way in Windows,                                                 
    shell aliases might not work for you.                                                                               
  - Always use quotation marks when defining a command, as in the examples.                                             
                                                                                                                        
         
  USAGE  
         
    glab alias set <alias name> '<command>' [--flags]                            
            
  EXAMPLES  
            
    $ glab alias set mrv 'mr view'                                               
    $ glab mrv -w 123                                                            
    > glab mr view -w 123                                                        
                                                                                 
    $ glab alias set createissue 'glab create issue --title "$1"'                
    $ glab createissue "My Issue" --description "Something is broken."           
    > glab create issue --title "My Issue" --description "Something is broken."  
                                                                                 
    $ glab alias set --shell igrep 'glab issue list --assignee="$1" | grep $2'   
    $ glab igrep user foo                                                        
    > glab issue list --assignee="user" | grep "foo"                             
         
  FLAGS  
         
    -h --help   Show help for this command.
    -s --shell  Declare an alias to be passed through a shell interpreter.
```


### glab-api/SKILL.md

---
name: glab-api
description: Make direct GitLab REST API calls for advanced queries and operations not covered by other glab commands. Use when accessing GitLab API endpoints directly, making custom API requests, or fetching data in JSON format. Triggers on API call, REST API, GitLab API, JSON query, advanced query.
---

# glab api

## Overview

```

  Makes an authenticated HTTP request to the GitLab API, and prints the response.                                       
  The endpoint argument should either be a path of a GitLab API v4 endpoint, or                                         
  `graphql` to access the GitLab GraphQL API.                                                                           
                                                                                                                        
  - [GitLab REST API documentation](https://docs.gitlab.com/api/)                                                       
  - [GitLab GraphQL documentation](https://docs.gitlab.com/api/graphql/)                                                
                                                                                                                        
  If the current directory is a Git directory, uses the GitLab authenticated host in the current                        
  directory. Otherwise, `gitlab.com` will be used.                                                                      
  To override the GitLab hostname, use `--hostname`.                                                                    
                                                                                                                        
  These placeholder values, when used in the endpoint argument, are                                                     
  replaced with values from the repository of the current directory:                                                    
                                                                                                                        
  - `:branch`                                                                                                           
  - `:fullpath`                                                                                                         
  - `:group`                                                                                                            
  - `:id`                                                                                                               
  - `:namespace`                                                                                                        
  - `:repo`                                                                                                             
  - `:user`                                                                                                             
  - `:username`                                                                                                         
                                                                                                                        
  Methods: the default HTTP request method is `GET`, if no parameters are added,                                        
  and `POST` otherwise. Override the method with `--method`.                                                            
                                                                                                                        
  Pass one or more `--raw-field` values in `key=value` format to add                                                    
  JSON-encoded string parameters to the `POST` body.                                                                    
                                                                                                                        
  The `--field` flag behaves like `--raw-field` with magic type conversion based                                        
  on the format of the value:                                                                                           
                                                                                                                        
  - Literal values `true`, `false`, `null`, and integer numbers are converted to                                        
    appropriate JSON types.                                                                                             
  - Placeholder values `:namespace`, `:repo`, and `:branch` are populated with values                                   
    from the repository of the current directory.                                                                       
  - If the value starts with `@`, the rest of the value is interpreted as a                                             
    filename to read the value from. Pass `-` to read from standard input.                                              
                                                                                                                        
  For GraphQL requests, all fields other than `query` and `operationName` are                                           
  interpreted as GraphQL variables.                                                                                     
                                                                                                                        
  Raw request body can be passed from the outside via a file specified by `--input`.                                    
  Pass `-` to read from standard input. In this mode, parameters specified with                                         
  `--field` flags are serialized into URL query parameters.                                                             
                                                                                                                        
  In `--paginate` mode, all pages of results are requested sequentially until                                           
  no more pages of results remain. For GraphQL requests:                                                                
                                                                                                                        
  - The original query must accept an `$endCursor: String` variable.                                                    
  - The query must fetch the `pageInfo{ hasNextPage, endCursor }` set of fields from a collection.                      
                                                                                                                        
  The `--output` flag controls the output format:                                                                       
                                                                                                                        
  - `json` (default): Pretty-printed JSON. Arrays are output as a single JSON array.                                    
  - `ndjson`: Newline-delimited JSON (also known as JSONL or JSON Lines). Each array element                            
    or object is output on a separate line. This format is more memory-efficient for large datasets                     
    and works well with tools like `jq`. See https://github.com/ndjson/ndjson-spec and                                  
    https://jsonlines.org/ for format specifications.                                                                   
                                                                                                                        
         
  USAGE  
         
    glab api <endpoint> [--flags]                                                   
            
  EXAMPLES  
            
    $ glab api projects/:fullpath/releases                                          
    $ glab api projects/gitlab-com%2Fwww-gitlab-com/issues                          
    $ glab api issues --paginate                                                    
    $ glab api issues --paginate --output ndjson                                    
    $ glab api issues --paginate --output ndjson | jq 'select(.state == "opened")'  
    $ glab api graphql -f query="query { currentUser { username } }"                
    $ glab api graphql -f query='
    query {
      project(fullPath: "gitlab-org/gitlab-docs") {
        name
        forksCount
        statistics {
          wikiSize
        }
        issuesEnabled
        boards {
          nodes {
            id
            name
          }
        }
      }
    }
    '                                                                               
                                                                                    
    $ glab api graphql --paginate -f query='
    query($endCursor: String) {
      project(fullPath: "gitlab-org/graphql-sandbox") {
        name
        issues(first: 2, after: $endCursor) {
          edges {
            node {
              title
            }
          }
          pageInfo {
            endCursor
            hasNextPage
          }
        }
      }
    }
    '                                                                              
         
  FLAGS  
         
    -F --field      Add a parameter of inferred type. Changes the default HTTP method to "POST".
    -H --header     Add an additional HTTP request header.
    -h --help       Show help for this command.
    --hostname      The GitLab hostname for the request. Defaults to 'gitlab.com', or the authenticated host in the current Git directory.
    -i --include    Include HTTP response headers in the output.
    --input         The file to use as the body for the HTTP request.
    -X --method     The HTTP method for the request. (GET)
    --output        Format output as: json, ndjson. (json)
    --paginate      Make additional HTTP requests to fetch all pages of results.
    -f --raw-field  Add a string parameter.
    --silent        Do not print the response body.
```

## Quick start

```bash
glab api --help
```

## Subcommands

This command has no subcommands.

### glab-attestation/SKILL.md

---
name: glab-attestation
description: Work with GitLab attestations for software supply chain security including artifact verification and provenance. Use when verifying software artifacts, managing attestations, or working with supply chain security. Triggers on attestation, verify artifact, provenance, supply chain security.
---

# glab attestation

## Overview

```

  Manage software attestations. (EXPERIMENTAL)                                                                          
         
  USAGE  
         
    glab attestation <command> [command] [--flags]                                    
            
  EXAMPLES  
            
    # Verify attestation for the filename.txt file in the gitlab-org/gitlab project.  
    $ glab attestation verify gitlab-org/gitlab filename.txt                          
                                                                                      
    # Verify attestation for the filename.txt file in the project with ID 123.        
    $ glab attestation verify 123 filename.txt                                        
            
  COMMANDS  
            
    verify <project_id> <artifact_path>  Verify the provenance of a specific artifact or file. (EXPERIMENTAL)
         
  FLAGS  
         
    -h --help                            Show help for this command.
```

## Quick start

```bash
glab attestation --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-attestation/references/commands.md

# glab attestation help

> Help output captured from `glab attestation --help`.

```

  Manage software attestations. (EXPERIMENTAL)                                                                          
         
  USAGE  
         
    glab attestation <command> [command] [--flags]                                    
            
  EXAMPLES  
            
    # Verify attestation for the filename.txt file in the gitlab-org/gitlab project.  
    $ glab attestation verify gitlab-org/gitlab filename.txt                          
                                                                                      
    # Verify attestation for the filename.txt file in the project with ID 123.        
    $ glab attestation verify 123 filename.txt                                        
            
  COMMANDS  
            
    verify <project_id> <artifact_path>  Verify the provenance of a specific artifact or file. (EXPERIMENTAL)
         
  FLAGS  
         
    -h --help                            Show help for this command.
```

## attestation verify

```

  This command is experimental.                                                                                         
                                                                                                                        
  For more information about attestations, see:                                                                         
                                                                                                                        
  - [Attestations API](https://docs.gitlab.com/api/attestations/)                                                       
  - [SLSA provenance specification](https://docs.gitlab.com/ci/pipeline_security/slsa/provenance_v1/)                   
  - [SLSA Software attestations](https://slsa.dev/attestation-model)                                                    
                                                                                                                        
  This command requires the cosign binary. To install it, see, [Cosign                                                  
  installation](https://docs.sigstore.dev/cosign/system_config/installation/).                                          
                                                                                                                        
  This command works with GitLab.com only.                                                                              
                                                                                                                        
         
  USAGE  
         
    glab attestation verify <project_id> <artifact_path> [--flags]                    
            
  EXAMPLES  
            
    # Verify attestation for the filename.txt file in the gitlab-org/gitlab project.  
    $ glab attestation verify gitlab-org/gitlab filename.txt                          
                                                                                      
    # Verify attestation for the filename.txt file in the project with ID 123.        
    $ glab attestation verify 123 filename.txt                                        
         
  FLAGS  
         
    -h --help  Show help for this command.
```


### glab-auth/SKILL.md

---
name: glab-auth
description: Manage GitLab CLI authentication including login/logout, check auth status, switch accounts, and configure Docker registry access. Use when setting up glab for first time, troubleshooting auth issues, switching GitLab instances/accounts, or configuring Docker to pull from GitLab registry. Triggers on auth, login, logout, authentication, credentials, token, Docker registry.
---

# glab auth

Manage GitLab CLI authentication.

## Quick start

```bash
# Interactive login
glab auth login

# Check current auth status
glab auth status

# Login to different instance
glab auth login --hostname gitlab.company.com

# Logout
glab auth logout
```

## Workflows

### First-time setup

1. Run `glab auth login`
2. Choose authentication method (token or browser)
3. Follow prompts for your GitLab instance
4. Verify with `glab auth status`

### Switching accounts/instances

1. **Logout from current:**
   ```bash
   glab auth logout
   ```

2. **Login to new instance:**
   ```bash
   glab auth login --hostname gitlab.company.com
   ```

3. **Verify:**
   ```bash
   glab auth status
   ```

### Docker registry access

1. **Configure Docker helper:**
   ```bash
   glab auth configure-docker
   ```

2. **Verify Docker can authenticate:**
   ```bash
   docker login registry.gitlab.com
   ```

3. **Pull private images:**
   ```bash
   docker pull registry.gitlab.com/group/project/image:tag
   ```

## Troubleshooting

**"401 Unauthorized" errors:**
- Check status: `glab auth status`
- Verify token hasn't expired (check GitLab settings)
- Re-authenticate: `glab auth login`

**Multiple instances:**
- Use `--hostname` flag to specify instance
- Each instance maintains separate auth

**Docker authentication fails:**
- Re-run: `glab auth configure-docker`
- Check Docker config: `cat ~/.docker/config.json`
- Verify helper is set: `"credHelpers": { "registry.gitlab.com": "glab-cli" }`

## Subcommands

See [references/commands.md](references/commands.md) for detailed flag documentation:
- `login` - Authenticate with GitLab instance
- `logout` - Log out of GitLab instance
- `status` - View authentication status
- `configure-docker` - Configure Docker to use GitLab registry
- `docker-helper` - Docker credential helper
- `dpop-gen` - Generate DPoP token

## Related Skills

**Initial setup:**
- After authentication, see `glab-config` to set CLI defaults
- See `glab-ssh-key` for SSH key management
- See `glab-gpg-key` for commit signing setup

**Repository operations:**
- See `glab-repo` for cloning repositories
- Authentication required before first clone/push


### glab-auth/references/commands.md

# glab auth subcommands

Source: <https://docs.gitlab.com/cli/auth/>

> Help output captured from `glab auth <subcommand> --help`.

## login

```
Authenticate with a GitLab instance.
  You can pass in a token on standard input by using `--stdin`.
  The minimum required scopes for the token are: `api`, `write_repository`.
  Configuration and credentials are stored in the global configuration file (default `~/.config/glab-cli/config.yml`)

  When running in interactive mode inside a Git repository, `glab` will automatically detect
  GitLab instances from your Git remotes and present them as options, saving you from having to
  manually type the hostname.


  USAGE

    glab auth login [--flags]

  EXAMPLES

    # Start interactive setup
    # (If in a Git repository, glab will detect and suggest GitLab instances from remotes)
    $ glab auth login

    # Authenticate against `gitlab.com` by reading the token from a file
    $ glab auth login --stdin < myaccesstoken.txt

    # Authenticate with GitLab Self-Managed or GitLab Dedicated
    $ glab auth login --hostname salsa.debian.org

    # Non-interactive setup
    $ glab auth login --hostname gitlab.example.org --token glpat-xxx --api-host gitlab.example.org:3443 --api-prot…

    # Non-interactive setup reading token from a file
    $ glab auth login --hostname gitlab.example.org --api-host gitlab.example.org:3443 --api-protocol https --git-p…

    # Non-interactive CI/CD setup
    $ glab auth login --hostname $CI_SERVER_HOST --job-token $CI_JOB_TOKEN

  FLAGS

    -a --api-host      Api host url.
    -p --api-protocol  Api protocol: https, http
    -g --git-protocol  Git protocol: ssh, https, http
    -h --help          Show help for this command.
    --hostname         The hostname of the GitLab instance to authenticate with.
    -j --job-token     Ci job token.
    --stdin            Read token from standard input.
    -t --token         Your GitLab access token.
    --use-keyring      Store token in your operating system's keyring.
```

## logout

```
Logout from a GitLab instance.
  Configuration and credentials are stored in the global configuration file (default `~/.config/glab-cli/config.yml`)


  USAGE

    glab auth logout [--flags]

  EXAMPLES

    Logout of a specific instance
    - glab auth logout --hostname gitlab.example.com

  FLAGS

    -h --help   Show help for this command.
    --hostname  The hostname of the GitLab instance.
```

## status

```
Verifies and displays information about your authentication state.

  By default, this command checks the authentication state of the GitLab instance
  determined by your current context (`git remote`, `GITLAB_HOST` environment variable,
  or configuration). Use `--all` to check all configured instances, or `--hostname` to
  check a specific instance.


  USAGE

    glab auth status [--flags]

  FLAGS

    -a --all         Check all configured instances.
    -h --help        Show help for this command.
    --hostname       Check a specific instance's authentication status.
    -t --show-token  Display the authentication token.
```

## configure-docker

```
Register glab as a Docker credential helper

  USAGE

    glab auth configure-docker [--flags]

  FLAGS

    -h --help  Show help for this command.
```

## docker-helper

```
A Docker credential helper for GitLab container registries

  USAGE

    glab auth docker-helper [--flags]

  FLAGS

    -h --help  Show help for this command.
```

## dpop-gen

```
Demonstrating-proof-of-possession (DPoP) is a technique to
  cryptographically bind personal access tokens to their owners. This command provides
  the tools to manage the client aspects of DPoP. It generates a DPoP proof JWT
  (JSON Web Token).

  Prerequisites:

  - You must have a SSH key pair in RSA, ed25519, or ECDSA format.
  - You have enabled DPoP for your account, as described in the [GitLab
  documentation.](https://docs.gitlab.com/user/profile/personal_access_tokens/#require-dpop-headers-with-personal-
  access-tokens)

  Use the JWT in combination with a Personal Access Token (PAT) to authenticate to
  the GitLab API. Your JWT remains valid for 5 minutes. After it expires, you must
  generate another token. Your SSH private key is then used to sign the JWT.

  This feature is experimental. It might be broken or removed without any prior notice.
  Read more about what experimental features mean at
  https://docs.gitlab.com/policy/development_stages_support/

  Use experimental features at your own risk.


  USAGE

    glab auth dpop-gen [--flags]

  EXAMPLES

    # Generate a DPoP JWT for authentication to GitLab
    $ glab auth dpop-gen [flags]
    $ glab auth dpop-gen --private-key "~/.ssh/id_rsa" --pat "glpat-xxxxxxxxxxxxxxxxxxxx"

    # No PAT required if you previously used the 'glab auth login' command with a PAT
    $ glab auth dpop-gen --private-key "~/.ssh/id_rsa"

    # Generate a DPoP JWT for a different GitLab instance
    $ glab auth dpop-gen --private-key "~/.ssh/id_rsa" --hostname "https://gitlab.com"

  FLAGS

    -h --help         Show help for this command.
    --hostname        The hostname of the GitLab instance to authenticate with. Defaults to 'gitlab.com'. (gitlab.com)
    --pat             Personal Access Token (PAT) to generate a DPoP proof for. Defaults to the token set with 'glab auth login'. Returns an error if both are empty.
    -p --private-key  Location of the private SSH key on the local system.
```

### glab-changelog/SKILL.md

---
name: glab-changelog
description: Generate changelogs from GitLab releases, tags, and commits. Use when creating release notes, generating changelog files, or documenting version history. Triggers on changelog, release notes, version history, generate changelog.
---

# glab changelog

## Overview

```

  Interact with the changelog API.                                                                                      
         
  USAGE  
         
    glab changelog <command> [command] [--flags]  
            
  COMMANDS  
            
    generate [--flags]  Generate a changelog for the repository or project.
         
  FLAGS  
         
    -h --help           Show help for this command.
```

## Quick start

```bash
glab changelog --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-changelog/references/commands.md

# glab changelog help

> Help output captured from `glab changelog --help`.

```

  Interact with the changelog API.                                                                                      
         
  USAGE  
         
    glab changelog <command> [command] [--flags]  
            
  COMMANDS  
            
    generate [--flags]  Generate a changelog for the repository or project.
         
  FLAGS  
         
    -h --help           Show help for this command.
```

## changelog generate

```

  Generate a changelog for the repository or project.                                                                   
         
  USAGE  
         
    glab changelog generate [--flags]  
            
  EXAMPLES  
            
    # Generate a changelog             
    $ glab changelog generate          
         
  FLAGS  
         
    --config-file  Path of the changelog configuration file in the project's Git repository. Defaults to '.gitlab/changelog_config.yml'.
    --date         Date and time of the release. Uses ISO 8601 (`2016-03-11T03:45:40Z`) format. Defaults to the current time.
    --from         Start of the range of commits (as a SHA) to use when generating the changelog. This commit itself isn't included in the list.
    -h --help      Show help for this command.
    --to           End of the range of commits (as a SHA) to use when generating the changelog. This commit is included in the list. Defaults to the HEAD of the project's default branch.
    --trailer      The Git trailer to use for including commits. Defaults to 'Changelog'.
    -v --version   Version to generate the changelog for. Must follow semantic versioning. Defaults to the version of the local checkout, like using 'git describe'.
```


### glab-check-update/SKILL.md

---
name: glab-check-update
description: Check for glab CLI updates and view latest version information. Use when checking if glab is up to date or finding available updates. Triggers on update glab, check version, glab version, CLI update.
---

# glab check-update

## Overview

```

  Checks for the latest version of glab available on GitLab.com.                                                        
                                                                                                                        
  When run explicitly, this command always checks for updates regardless of when the last check occurred.               
                                                                                                                        
  When run automatically after other glab commands, it checks for updates at most once every 24 hours.                  
                                                                                                                        
  To disable the automatic update check entirely, run 'glab config set check_update false'.                             
  To re-enable the automatic update check, run 'glab config set check_update true'.                                     
                                                                                                                        
         
  USAGE  
         
    glab check-update [--flags]  
         
  FLAGS  
         
    -h --help  Show help for this command.
```

## Quick start

```bash
glab check-update --help
```

## Subcommands

This command has no subcommands.

### glab-ci/SKILL.md

---
name: glab-ci
description: Work with GitLab CI/CD pipelines, jobs, and artifacts. Use when checking pipeline status, viewing job logs, debugging CI failures, triggering manual jobs, downloading artifacts, validating .gitlab-ci.yml, or managing pipeline runs. Triggers on pipeline, CI/CD, job, build, deployment, artifact, pipeline status, failed build, CI logs.
---

# glab ci

Work with GitLab CI/CD pipelines, jobs, and artifacts.

## Quick start

```bash
# View current pipeline status
glab ci status

# View detailed pipeline info
glab ci view

# Watch job logs in real-time
glab ci trace <job-id>

# Download artifacts
glab ci artifact main build-job

# Validate CI config
glab ci lint
```

## Pipeline Configuration

### Getting started with .gitlab-ci.yml

**Use ready-made templates:**

See [templates/](templates/) for production-ready pipeline configurations:
- `nodejs-basic.yml` - Simple Node.js CI/CD
- `nodejs-multistage.yml` - Multi-environment deployments
- `docker-build.yml` - Container builds and deployments

**Validate templates before using:**
```bash
glab ci lint --path templates/nodejs-basic.yml
```

**Best practices guide:**

For detailed configuration guidance, see [references/pipeline-best-practices.md](references/pipeline-best-practices.md):
- Caching strategies
- Multi-stage pipeline patterns
- Coverage reporting integration
- Security scanning
- Performance optimization
- Environment-specific configurations

## Common workflows

### Debugging pipeline failures

1. **Check pipeline status:**
   ```bash
   glab ci status
   ```

2. **View failed jobs:**
   ```bash
   glab ci view --web  # Opens in browser for visual review
   ```

3. **Get logs for failed job:**
   ```bash
   # Find job ID from ci view output
   glab ci trace 12345678
   ```

4. **Retry failed job:**
   ```bash
   glab ci retry 12345678
   ```

**Automated debugging:**

For quick failure diagnosis, use the debug script:
```bash
scripts/ci-debug.sh 987654
```

This automatically: finds all failed jobs → shows logs → suggests next steps.

### Working with manual jobs

1. **View pipeline with manual jobs:**
   ```bash
   glab ci view
   ```

2. **Trigger manual job:**
   ```bash
   glab ci trigger <job-id>
   ```

### Artifact management

**Download build artifacts:**
```bash
glab ci artifact main build-job
```

**Download from specific pipeline:**
```bash
glab ci artifact main build-job --pipeline-id 987654
```

### CI configuration

**Validate before pushing:**
```bash
glab ci lint
```

**Validate specific file:**
```bash
glab ci lint --path .gitlab-ci-custom.yml
```

### Pipeline operations

**List recent pipelines:**
```bash
glab ci list --per-page 20
```

**Run new pipeline:**
```bash
glab ci run
```

**Run with variables:**
```bash
glab ci run --variables KEY1=value1 --variables KEY2=value2
```

**Cancel running pipeline:**
```bash
glab ci cancel <pipeline-id>
```

**Delete old pipeline:**
```bash
glab ci delete <pipeline-id>
```

## Troubleshooting

### Runtime Issues

**Pipeline stuck/pending:**
- Check runner availability: View pipeline in web UI
- Check job logs: `glab ci trace <job-id>`
- Cancel and retry: `glab ci cancel <id>` then `glab ci run`

**Job failures:**
- View logs: `glab ci trace <job-id>`
- Check artifact uploads: Verify paths in job output
- Validate config: `glab ci lint`

### Configuration Issues

**Cache not working:**
```bash
# Verify cache key matches lockfile
cache:
  key:
    files:
      - package-lock.json  # Must match actual file name

# Check cache paths are created by jobs
cache:
  paths:
    - node_modules/  # Verify this directory exists after install
```

**Jobs running in wrong order:**
```bash
# Add explicit dependencies with 'needs'
build:
  needs: [lint, test]  # Waits for both to complete
  script:
    - npm run build
```

**Slow builds:**
1. Check cache configuration (see [pipeline-best-practices.md](references/pipeline-best-practices.md#caching-strategies))
2. Parallelize independent jobs:
   ```yaml
   lint:eslint:
     script: npm run lint:eslint
   lint:prettier:
     script: npm run lint:prettier
   ```
3. Use smaller Docker images (`node:20-alpine` vs `node:20`)
4. Optimize artifact sizes (exclude unnecessary files)

**Artifacts not available in later stages:**
```yaml
build:
  artifacts:
    paths:
      - dist/
    expire_in: 1 hour  # Extend if later jobs run after expiry

deploy:
  needs:
    - job: build
      artifacts: true  # Explicitly download artifacts
```

**Coverage not showing in MR:**
```yaml
test:
  script:
    - npm test -- --coverage
  coverage: '/Lines\s*:\s*(\d+\.\d+)%/'  # Regex must match output
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml
```

### Performance Optimization Workflow

**1. Identify slow pipelines:**
```bash
glab ci list --per-page 20
```

**2. Analyze job duration:**
```bash
glab ci view --web  # Visual timeline shows bottlenecks
```

**3. Common optimizations:**
- **Parallelize:** Run independent jobs simultaneously
- **Cache aggressively:** Cache dependencies, build outputs
- **Fail fast:** Run quick checks (lint) before slow ones (build)
- **Optimize Docker layers:** Use multi-stage builds, smaller base images
- **Reduce artifact size:** Exclude source maps, test files

**4. Validate improvements:**
```bash
# Compare pipeline duration before/after
glab ci list --per-page 5
```

**See also:** [pipeline-best-practices.md](references/pipeline-best-practices.md#performance-optimization) for detailed optimization strategies.

## Related Skills

**Job-specific operations:**
- See `glab-job` for individual job commands (list, view, retry, cancel)
- Use `glab-ci` for pipeline-level, `glab-job` for job-level

**Pipeline triggers and schedules:**
- See `glab-schedule` for scheduled pipeline automation
- See `glab-variable` for managing CI/CD variables

**MR integration:**
- See `glab-mr` for merge operations
- Use `glab mr merge --when-pipeline-succeeds` for CI-gated merges

**Automation:**
- Script: `scripts/ci-debug.sh` for quick failure diagnosis

**Configuration Resources:**
- [templates/](templates/) - Ready-to-use pipeline templates
- [pipeline-best-practices.md](references/pipeline-best-practices.md) - Comprehensive configuration guide
- [commands.md](references/commands.md) - Complete command reference

## Command reference

For complete command documentation and all flags, see [references/commands.md](references/commands.md).

**Available commands:**
- `status` - View pipeline status for current branch
- `view` - View detailed pipeline info
- `list` - List recent pipelines
- `trace` - View job logs (real-time or completed)
- `run` - Create/run new pipeline
- `retry` - Retry failed job
- `cancel` - Cancel running pipeline/job
- `delete` - Delete pipeline
- `trigger` - Trigger manual job
- `artifact` - Download job artifacts
- `lint` - Validate .gitlab-ci.yml
- `config` - Work with CI/CD configuration
- `get` - Get JSON of pipeline
- `run-trig` - Run pipeline trigger

### glab-ci/references/commands.md

# glab ci help

> Help output captured from `glab ci --help`.

```

  Work with GitLab CI/CD pipelines and jobs.                                                                            
         
  USAGE  
         
    glab ci <command> [command] [--flags]  
            
  COMMANDS  
            
    artifact <refName> <jobName> [--flags]  Download all artifacts from the last pipeline.
    cancel <command> [command]              Cancel a running pipeline or job.
    config <command> [command] [--flags]    Work with GitLab CI/CD configuration.
    delete <id> [--flags]                   Delete CI/CD pipelines.
    get [--flags]                           Get JSON of a running CI/CD pipeline on the current or other specified branch.
    lint [--flags]                          Checks if your `.gitlab-ci.yml` file is valid.
    list [--flags]                          Get the list of CI/CD pipelines.
    retry <job-id> [--flags]                Retry a CI/CD job.
    run [--flags]                           Create or run a new CI/CD pipeline.
    run-trig [--flags]                      Run a CI/CD pipeline trigger.
    status [--flags]                        View a running CI/CD pipeline on current or other branch specified.
    trace [<job-id>] [--flags]              Trace a CI/CD job log in real time.
    trigger <job-id> [--flags]              Trigger a manual CI/CD job.
    view [branch/tag] [--flags]             View, run, trace, log, and cancel CI/CD job's current pipeline.
         
  FLAGS  
         
    -h --help                               Show help for this command.
    -R --repo                               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci artifact

```
Command "artifact" is deprecated, use 'glab job artifact' instead.

  Download all artifacts from the last pipeline.                                                                        
         
  USAGE  
         
    glab ci artifact <refName> <jobName> [--flags]               
            
  EXAMPLES  
            
    # Download all artifacts from the main branch and build job  
    $ glab ci artifact main build                                
    $ glab ci artifact main deploy --path="artifacts/"           
         
  FLAGS  
         
    -h --help  Show help for this command.
    -p --path  Path to download the artifact files. (./)
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci cancel

```

  Cancel a running pipeline or job.                                                                                     
         
  USAGE  
         
    glab ci cancel <command> [command] [--flags]  
            
  COMMANDS  
            
    job <id> [--flags]       Cancel CI/CD jobs.
    pipeline <id> [--flags]  Cancel CI/CD pipelines.
         
  FLAGS  
         
    -h --help                Show help for this command.
    -R --repo                Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci config

```

  Work with GitLab CI/CD configuration.                                                                                 
         
  USAGE  
         
    glab ci config <command> [command] [--flags]  
            
  COMMANDS  
            
    compile    View the fully expanded CI/CD configuration.
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci delete

```

  Delete CI/CD pipelines.                                                                                               
         
  USAGE  
         
    glab ci delete <id> [--flags]                      
            
  EXAMPLES  
            
    $ glab ci delete 34                                
    $ glab ci delete 12,34,2                           
    $ glab ci delete --source=api                      
    $ glab ci delete --status=failed                   
    $ glab ci delete --older-than 24h                  
    $ glab ci delete --older-than 24h --status=failed  
         
  FLAGS  
         
    --dry-run     Simulate process, but do not delete anything.
    -h --help     Show help for this command.
    --older-than  Filter pipelines older than the given duration. Valid units: h, m, s, ms, us, ns. (0s)
    --page        Page number.
    --paginate    Make additional HTTP requests to fetch all pages of projects before cloning. Respects '--per-page'.
    --per-page    Number of items to list per page.
    -R --repo     Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --source      Filter pipelines by source: api, chat, external, external_pull_request_event, merge_request_event, ondemand_dast_scan, ondemand_dast_validation, parent_pipeline, pipeline, push, schedule, security_orchestration_policy, trigger, web, webide.
    -s --status   Delete pipelines by status: running, pending, success, failed, canceled, skipped, created, manual.
```

## ci get

```

  Get JSON of a running CI/CD pipeline on the current or other specified branch.                                        
         
  USAGE  
         
    glab ci get [--flags]               
            
  EXAMPLES  
            
    $ glab ci get                       
    $ glab ci -R some/project -p 12345  
         
  FLAGS  
         
    -b --branch            Check pipeline status for a branch. (default current branch)
    -h --help              Show help for this command.
    -F --output            Format output. Options: text, json. (text)
    -p --pipeline-id       Provide pipeline ID.
    -R --repo              Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -d --with-job-details  Show extended job information.
    --with-variables       Show variables in pipeline. Requires the Maintainer role.
```

## ci lint

```

  Checks if your `.gitlab-ci.yml` file is valid.                                                                        
         
  USAGE  
         
    glab ci lint [--flags]                          
            
  EXAMPLES  
            
    # Uses .gitlab-ci.yml in the current directory  
    $ glab ci lint                                  
    $ glab ci lint .gitlab-ci.yml                   
    $ glab ci lint path/to/.gitlab-ci.yml           
         
  FLAGS  
         
    --dry-run       Run pipeline creation simulation.
    -h --help       Show help for this command.
    --include-jobs  Response includes the list of jobs that would exist in a static check or pipeline simulation.
    --ref           When 'dry-run' is true, sets the branch or tag context for validating the CI/CD YAML configuration.
    -R --repo       Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci list

```

  Get the list of CI/CD pipelines.                                                                                      
         
  USAGE  
         
    glab ci list [--flags]          
            
  EXAMPLES  
            
    $ glab ci list                  
    $ glab ci list --status=failed  
         
  FLAGS  
         
    -h --help            Show help for this command.
    -n --name            Return only pipelines with the given name.
    -o --order           Order pipelines by this field. Options: id, status, ref, updated_at, user_id. (id)
    -F --output          Format output. Options: text, json. (text)
    -p --page            Page number. (1)
    -P --per-page        Number of items to list per page. (30)
    -r --ref             Return only pipelines for given ref.
    -R --repo            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --scope              Return only pipelines with the given scope: {running|pending|finished|branches|tags}
    --sha                Return only pipelines with the given SHA.
    --sort               Sort direction for --order field: asc or desc. (desc)
    --source             Return only pipelines triggered via the given source. See https://docs.gitlab.com/ci/jobs/job_rules/#ci_pipeline_source-predefined-variable for full list. Commonly used options: {merge_request_event|parent_pipeline|pipeline|push|trigger}
    -s --status          Get pipeline with this status. Options: running, pending, success, failed, canceled, skipped, created, manual, waiting_for_resource, preparing, scheduled
    -a --updated-after   Return only pipelines updated after the specified date. Expected in ISO 8601 format (2019-03-15T08:00:00Z).
    -b --updated-before  Return only pipelines updated before the specified date. Expected in ISO 8601 format (2019-03-15T08:00:00Z).
    -u --username        Return only pipelines triggered by the given username.
    -y --yaml-errors     Return only pipelines with invalid configurations.
```

## ci retry

```

  Retry a CI/CD job.                                                                                                    
         
  USAGE  
         
    glab ci retry <job-id> [--flags]       
            
  EXAMPLES  
            
    # Interactively select a job to retry  
    $ glab ci retry                        
                                           
    # Retry job with ID 224356863          
    $ glab ci retry 224356863              
                                           
    # Retry job with the name 'lint'       
    $ glab ci retry lint                   
         
  FLAGS  
         
    -b --branch       The branch to search for the job. (default current branch)
    -h --help         Show help for this command.
    -p --pipeline-id  The pipeline ID to search for the job.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci run

```

  The `--branch` option is available for all pipeline types.                                                            
                                                                                                                        
  The options for variables are incompatible with merge request pipelines.                                              
  If used with merge request pipelines, the command fails with a message like `ERROR: if any flags in the group [output 
  output-format] are set none of the others can be`                                                                     
                                                                                                                        
  Specify one or more pipeline inputs using the `-i` or `--input` flag for each                                         
  input. Each input flag uses the format `key:value`.                                                                   
                                                                                                                        
  The values are typed and will default to `string` unless a type is explicitly                                         
  specified. To specify a type, use the `type(value)` syntax. For example,                                              
  `key:string(value)` will pass the string `value` as the input.                                                        
                                                                                                                        
  Valid types are:                                                                                                      
                                                                                                                        
  - `string`: A string value. This is the default type. For example, `key:string(value)`.                               
  - `int`: An integer value. For example, `key:int(42)`.                                                                
  - `float`: A floating-point value. For example, `key:float(3.14)`.                                                    
  - `bool`: A boolean value. For example, `key:bool(true)`.                                                             
  - `array`: An array of strings. For example, `key:array(foo,bar)`.                                                    
                                                                                                                        
  An array of strings can be specified with a trailing comma. For example,                                              
  `key:array(foo,bar,)` will pass the array `[foo, bar]`. `array()` specifies an                                        
  empty array. To pass an array with the empty string, use `array(,)`.                                                  
                                                                                                                        
  Value arguments containing parentheses should be escaped from the shell with                                          
  quotes. For example, `--input key:array(foo,bar)` should be written as                                                
  `--input 'key:array(foo,bar)'`.                                                                                       
                                                                                                                        
         
  USAGE  
         
    glab ci run [--flags]                                                                                             
            
  EXAMPLES  
            
    $ glab ci run                                                                                                     
    $ glab ci run --variables \"key1:value,with,comma\"                                                               
    $ glab ci run -b main                                                                                             
    $ glab ci run --web                                                                                               
    $ glab ci run --mr                                                                                                
                                                                                                                      
    # Specify CI variables                                                                                            
    $ glab ci run -b main --variables-env key1:val1                                                                   
    $ glab ci run -b main --variables-env key1:val1,key2:val2                                                         
    $ glab ci run -b main --variables-env key1:val1 --variables-env key2:val2                                         
    $ glab ci run -b main --variables-file MYKEY:file1 --variables KEY2:some_value                                    
                                                                                                                      
    # Specify CI inputs                                                                                               
    $ glab ci run -b main --input key1:val1 --input key2:val2                                                         
    $ glab ci run -b main --input "replicas:int(3)" --input "debug:bool(false)" --input "regions:array(us-east,eu-w…  
                                                                                                                      
    // For an example of 'glab ci run -f' with a variables file, see                                                  
    // [Run a CI/CD pipeline with variables from a file](https://docs.gitlab.com/editor_extensions/gitlab_cli/#run-…  
    // in the GitLab documentation.                                                                                   
         
  FLAGS  
         
    -b --branch          Create pipeline on branch/ref <string>.
    -h --help            Show help for this command.
    -i --input           Pass inputs to pipeline in format '<key>:<value>'. Cannot be used for merge request pipelines. See documentation for examples.
    --mr                 Run merge request pipeline instead of branch pipeline.
    -R --repo            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --variables          Pass variables to pipeline in format <key>:<value>. Cannot be used for MR pipelines.
    --variables-env      Pass variables to pipeline in format <key>:<value>. Cannot be used for MR pipelines.
    --variables-file     Pass file contents as a file variable to pipeline in format <key>:<filename>. Cannot be used for MR pipelines.
    -f --variables-from  Json file with variables for pipeline execution. Expects array of hashes, each with at least 'key' and 'value'. Cannot be used for MR pipelines.
    -w --web             Open pipeline in a browser. Uses default browser, or browser specified in BROWSER environment variable.
```

## ci run-trig

```

  Specify one or more pipeline inputs using the `-i` or `--input` flag for each                                         
  input. Each input flag uses the format `key:value`.                                                                   
                                                                                                                        
  The values are typed and will default to `string` unless a type is explicitly                                         
  specified. To specify a type, use the `type(value)` syntax. For example,                                              
  `key:string(value)` will pass the string `value` as the input.                                                        
                                                                                                                        
  Valid types are:                                                                                                      
                                                                                                                        
  - `string`: A string value. This is the default type. For example, `key:string(value)`.                               
  - `int`: An integer value. For example, `key:int(42)`.                                                                
  - `float`: A floating-point value. For example, `key:float(3.14)`.                                                    
  - `bool`: A boolean value. For example, `key:bool(true)`.                                                             
  - `array`: An array of strings. For example, `key:array(foo,bar)`.                                                    
                                                                                                                        
  An array of strings can be specified with a trailing comma. For example,                                              
  `key:array(foo,bar,)` will pass the array `[foo, bar]`. `array()` specifies an                                        
  empty array. To pass an array with the empty string, use `array(,)`.                                                  
                                                                                                                        
  Value arguments containing parentheses should be escaped from the shell with                                          
  quotes. For example, `--input key:array(foo,bar)` should be written as                                                
  `--input 'key:array(foo,bar)'`.                                                                                       
                                                                                                                        
         
  USAGE  
         
    glab ci run-trig [--flags]                                                                                        
            
  EXAMPLES  
            
    $ glab ci run-trig -t xxxx                                                                                        
    $ glab ci run-trig -t xxxx -b main                                                                                
                                                                                                                      
    # Specify CI variables                                                                                            
    $ glab ci run-trig -t xxxx -b main --variables key1:val1                                                          
    $ glab ci run-trig -t xxxx -b main --variables key1:val1,key2:val2                                                
    $ glab ci run-trig -t xxxx -b main --variables key1:val1 --variables key2:val2                                    
                                                                                                                      
    # Specify CI inputs                                                                                               
    $ glab ci run-trig -t xxxx -b main --input key1:val1 --input key2:val2                                            
    $ glab ci run-trig -t xxxx -b main --input "replicas:int(3)" --input "debug:bool(false)" --input "regions:array…  
         
  FLAGS  
         
    -b --branch  Create pipeline on branch or reference <string>.
    -h --help    Show help for this command.
    -i --input   Pass inputs to pipeline in format '<key>:<value>'. Cannot be used for merge request pipelines. See documentation for examples.
    -R --repo    Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -t --token   Pipeline trigger token. Can be omitted only if the `CI_JOB_TOKEN` environment variable is set.
    --variables  Pass variables to pipeline in the format <key>:<value>. Multiple variables can be comma-separated or specified by repeating the flag.
```

## ci status

```

  View a running CI/CD pipeline on current or other branch specified.                                                   
         
  USAGE  
         
    glab ci status [--flags]                   
            
  EXAMPLES  
            
    $ glab ci status --live                    
                                               
    # A more compact view                      
    $ glab ci status --compact                 
                                               
    # Get the pipeline for the main branch     
    $ glab ci status --branch=main             
                                               
    # Get the pipeline for the current branch  
    $ glab ci status                           
         
  FLAGS  
         
    -b --branch   Check pipeline status for a branch. (default current branch)
    -c --compact  Show status in compact format.
    -h --help     Show help for this command.
    -l --live     Show status in real time until the pipeline ends.
    -R --repo     Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci trace

```

  Trace a CI/CD job log in real time.                                                                                   
         
  USAGE  
         
    glab ci trace [<job-id>] [--flags]     
            
  EXAMPLES  
            
    # Interactively select a job to trace  
    $ glab ci trace                        
                                           
    # Trace job with ID 224356863          
    $ glab ci trace 224356863              
                                           
    # Trace job with the name 'lint'       
    $ glab ci trace lint                   
         
  FLAGS  
         
    -b --branch       The branch to search for the job. (default current branch)
    -h --help         Show help for this command.
    -p --pipeline-id  The pipeline ID to search for the job.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci trigger

```

  Trigger a manual CI/CD job.                                                                                           
         
  USAGE  
         
    glab ci trigger <job-id> [--flags]       
            
  EXAMPLES  
            
    # Interactively select a job to trigger  
    $ glab ci trigger                        
                                             
    # Trigger manual job with id 224356863   
    $ glab ci trigger 224356863              
                                             
    # Trigger manual job with name lint      
    $ glab ci trigger lint                   
         
  FLAGS  
         
    -b --branch       The branch to search for the job. (default current branch)
    -h --help         Show help for this command.
    -p --pipeline-id  The pipeline ID to search for the job.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ci view

```

  Supports viewing, running, tracing, and canceling jobs.                                                               
                                                                                                                        
  Use arrow keys to navigate jobs and logs.                                                                             
                                                                                                                        
  - `Enter` to toggle through a job's logs / traces, or display a child pipeline.                                       
    Trigger jobs are marked with a `»`.                                                                                 
  - `Esc` or `q` to close the logs or trace, or return to the parent pipeline.                                          
  - `Ctrl+R`, `Ctrl+P` to run, retry, or play a job. Use `Tab` or arrow keys to                                         
    navigate the modal, and `Enter` to confirm.                                                                         
  - `Ctrl+D` to cancel a job. If the selected job isn't running or pending,                                             
    quits the CI/CD view.                                                                                               
  - `Ctrl+Q` to quit the CI/CD view.                                                                                    
  - `Ctrl+Space` to suspend application and view the logs. Similar to `glab pipeline ci trace`.                         
  - Supports `vi` style bindings and arrow keys for navigating jobs and logs.                                           
                                                                                                                        
         
  USAGE  
         
    glab ci view [branch/tag] [--flags]                           
            
  EXAMPLES  
            
    # Uses current branch                                         
    $ glab pipeline ci view                                       
                                                                  
    # Get latest pipeline on main branch                          
    $ glab pipeline ci view main                                  
                                                                  
    # Just like the second example                                
    $ glab pipeline ci view -b main                               
                                                                  
    # Get latest pipeline on main branch of myusername/glab repo  
    $ glab pipeline ci view -b main -R myusername/glab            
         
  FLAGS  
         
    -b --branch      Check pipeline status for a branch or tag. Defaults to the current branch.
    -h --help        Show help for this command.
    -p --pipelineid  Check pipeline status for a specific pipeline ID.
    -R --repo        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -w --web         Open pipeline in a browser. Uses default browser, or browser specified in BROWSER variable.
```


### glab-ci/references/pipeline-best-practices.md

# GitLab CI Pipeline Best Practices

This reference provides best practices for writing effective `.gitlab-ci.yml` configurations that are fast, reliable, and maintainable.

## Table of Contents

- [Caching Strategies](#caching-strategies)
- [Multi-Stage Pipeline Patterns](#multi-stage-pipeline-patterns)
- [Coverage Reporting Integration](#coverage-reporting-integration)
- [Security Scanning](#security-scanning)
- [Common Pipeline Patterns](#common-pipeline-patterns)
- [Performance Optimization](#performance-optimization)
- [Environment-Specific Configurations](#environment-specific-configurations)

---

## Caching Strategies

Effective caching dramatically reduces build times by reusing dependencies and build artifacts across pipeline runs.

### Node.js Caching (node_modules)

**Best Practice: Cache based on lockfile hash**

```yaml
cache:
  key:
    files:
      - package-lock.json  # or yarn.lock, pnpm-lock.yaml
  paths:
    - node_modules/
    - .npm/  # npm cache directory
```

**Why it works:**
- Cache key updates only when dependencies change
- Avoids expensive `npm install` on every run
- `.npm/` caching speeds up `npm ci` even on cache miss

### Per-Job Caching

```yaml
variables:
  NPM_CONFIG_CACHE: "$CI_PROJECT_DIR/.npm"

cache:
  key: "$CI_COMMIT_REF_SLUG"
  paths:
    - node_modules/
    - .npm/
    - .next/cache/  # Next.js build cache

build:
  cache:
    key: "$CI_COMMIT_REF_SLUG"
    paths:
      - .next/  # Build output for reuse in deploy stage
    policy: push  # Only write to cache
```

### Cache Policies

- `pull` - Download cache, don't update it (default for most jobs)
- `push` - Upload cache, don't download it (good for install/build jobs)
- `pull-push` - Both download and upload (default when not specified)

**Example:**

```yaml
install:
  cache:
    policy: pull-push  # Update cache with fresh dependencies
  script:
    - npm ci

test:
  cache:
    policy: pull  # Only read cache, don't update
  script:
    - npm test
```

### Cache Invalidation

**Force cache refresh:**
```yaml
cache:
  key: "$CI_COMMIT_REF_SLUG-v2"  # Increment version to bust cache
```

**Branch-specific caching:**
```yaml
cache:
  key: "$CI_COMMIT_REF_SLUG"  # Different cache per branch
```

**Fallback cache keys:**
```yaml
cache:
  key:
    files:
      - package-lock.json
  fallback_keys:
    - "$CI_COMMIT_REF_SLUG"  # Use branch cache if lockfile cache miss
    - default                # Use default cache as last resort
```

---

## Multi-Stage Pipeline Patterns

Structure pipelines with clear stages for better parallelization and failure isolation.

### Standard Stages

```yaml
stages:
  - install      # Install dependencies once
  - lint         # Fast quality checks (fail early)
  - test         # Run test suites
  - build        # Create production artifacts
  - deploy       # Deploy to environments
```

### Dependencies Between Jobs

**Sequential execution:**

```yaml
build:
  stage: build
  needs: [lint, test]  # Wait for both to complete
  script:
    - npm run build
```

**Parallel execution:**

```yaml
lint:
  stage: lint
  script:
    - npm run lint

test:unit:
  stage: test
  script:
    - npm run test:unit

test:integration:
  stage: test
  script:
    - npm run test:integration
```

Both test jobs run in parallel since they don't depend on each other.

### Artifact Sharing Between Stages

```yaml
install:
  stage: install
  script:
    - npm ci
  artifacts:
    paths:
      - node_modules/
    expire_in: 1 hour  # Clean up after pipeline completes

build:
  stage: build
  needs:
    - job: install
      artifacts: true  # Download artifacts from install job
  script:
    - npm run build
  artifacts:
    paths:
      - dist/
      - .next/
    expire_in: 1 week
```

### Branch-Based Workflow

```yaml
deploy:staging:
  stage: deploy
  script:
    - deploy-to-staging.sh
  environment:
    name: staging
    url: https://staging.example.com
  only:
    - develop

deploy:production:
  stage: deploy
  script:
    - deploy-to-production.sh
  environment:
    name: production
    url: https://example.com
  only:
    - main
  when: manual  # Require manual approval
```

**Rules-based alternative (more flexible):**

```yaml
deploy:staging:
  stage: deploy
  script:
    - deploy-to-staging.sh
  environment:
    name: staging
  rules:
    - if: '$CI_COMMIT_BRANCH == "develop"'
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
      when: manual

deploy:production:
  stage: deploy
  script:
    - deploy-to-production.sh
  environment:
    name: production
  rules:
    - if: '$CI_COMMIT_BRANCH == "main"'
      when: manual
```

---

## Coverage Reporting Integration

Display test coverage directly in GitLab merge requests.

### Jest Coverage (Node.js)

```yaml
test:
  stage: test
  script:
    - npm test -- --coverage --coverageReporters=text --coverageReporters=lcov
  coverage: '/Lines\s*:\s*(\d+\.\d+)%/'  # Extract coverage percentage
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml
    paths:
      - coverage/
    expire_in: 30 days
```

**What this does:**
- `coverage: '/regex/'` - Extracts coverage percentage for badge display
- `coverage_report` - Enables MR diff coverage annotations
- `cobertura` format - GitLab's preferred coverage format

### Vitest Coverage

```yaml
test:
  stage: test
  script:
    - npm test -- --coverage --reporter=verbose
  coverage: '/All files[^|]*\|[^|]*\s+([\d\.]+)/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml
```

### Coverage Thresholds

**Fail pipeline if coverage drops:**

```yaml
test:
  script:
    - npm test -- --coverage --coverageThreshold='{"global":{"lines":80}}'
  allow_failure: false
```

### Coverage Badges

GitLab automatically generates coverage badges from the extracted percentage:

```markdown
![coverage](https://gitlab.com/your-group/your-project/badges/main/coverage.svg)
```

---

## Security Scanning

Integrate security scanning into your pipeline to catch vulnerabilities early.

### Dependency Scanning (npm audit)

```yaml
security:audit:
  stage: test
  script:
    - npm audit --audit-level=moderate
  allow_failure: true  # Don't block pipeline, but flag issues
```

**Stricter enforcement:**

```yaml
security:audit:
  script:
    - npm audit --audit-level=high --production
  allow_failure: false  # Block pipeline on high/critical vulnerabilities
```

### SAST (Static Application Security Testing)

**Using GitLab's built-in SAST:**

```yaml
include:
  - template: Security/SAST.gitlab-ci.yml

variables:
  SAST_EXCLUDED_PATHS: "spec,test,tests,tmp,node_modules"
```

### License Compliance

```yaml
license:check:
  stage: test
  script:
    - npx license-checker --onlyAllow "MIT;Apache-2.0;BSD-3-Clause;ISC"
  allow_failure: true
```

### Secret Detection

**Prevent secrets from being committed:**

```yaml
include:
  - template: Security/Secret-Detection.gitlab-ci.yml
```

### Docker Image Scanning

```yaml
container:scan:
  stage: test
  image: docker:latest
  services:
    - docker:dind
  script:
    - docker pull $CI_REGISTRY_IMAGE:latest
    - docker run --rm aquasec/trivy image $CI_REGISTRY_IMAGE:latest
```

---

## Common Pipeline Patterns

### Matrix Builds (Multiple Node Versions)

```yaml
test:
  stage: test
  parallel:
    matrix:
      - NODE_VERSION: ["16", "18", "20"]
  image: node:${NODE_VERSION}
  script:
    - npm ci
    - npm test
```

### Conditional Jobs

**Run only on merge requests:**

```yaml
lint:mr-only:
  stage: lint
  script:
    - npm run lint
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
```

**Run only on main branch:**

```yaml
deploy:
  stage: deploy
  script:
    - deploy.sh
  rules:
    - if: '$CI_COMMIT_BRANCH == "main"'
```

**Run on tags:**

```yaml
release:
  stage: deploy
  script:
    - create-release.sh
  rules:
    - if: '$CI_COMMIT_TAG'
```

### Manual Jobs with Auto-deploy Option

```yaml
deploy:production:
  stage: deploy
  script:
    - deploy.sh
  when: manual
  allow_failure: false  # Pipeline waits for manual trigger
  environment:
    name: production
    on_stop: stop:production  # Enable environment cleanup

stop:production:
  stage: deploy
  script:
    - cleanup.sh
  when: manual
  environment:
    name: production
    action: stop
```

### Retry Failed Jobs Automatically

```yaml
test:flaky:
  script:
    - npm run test:integration
  retry:
    max: 2
    when:
      - runner_system_failure
      - stuck_or_timeout_failure
```

### Timeout Configuration

```yaml
build:
  script:
    - npm run build
  timeout: 30m  # Override default 1h timeout
```

---

## Performance Optimization

### Fail Fast Strategy

Run quick checks before expensive ones:

```yaml
stages:
  - lint       # ~30 seconds
  - test       # ~2 minutes
  - build      # ~5 minutes
  - deploy     # ~3 minutes

lint:
  stage: lint
  script:
    - npm run lint
  allow_failure: false  # Stop pipeline immediately if fails

test:
  stage: test
  needs: [lint]  # Only run if lint passes
  script:
    - npm test
```

### Parallelize Independent Jobs

```yaml
lint:eslint:
  stage: lint
  script:
    - npm run lint:eslint

lint:prettier:
  stage: lint
  script:
    - npm run lint:prettier

lint:types:
  stage: lint
  script:
    - npm run check-types
```

All three lint jobs run simultaneously.

### Use Smaller Docker Images

```yaml
# ❌ Slow - full image download every time
image: node:20

# ✅ Fast - smaller alpine image
image: node:20-alpine

# ✅ Even faster - cache locally built image
image: $CI_REGISTRY_IMAGE/node-build:latest
```

### Optimize Artifact Size

```yaml
build:
  script:
    - npm run build
  artifacts:
    paths:
      - dist/
    exclude:
      - dist/**/*.map  # Exclude source maps
      - dist/**/*.test.js
    expire_in: 1 day  # Auto-cleanup
```

### Pipeline Efficiency Metrics

**Check pipeline duration:**
```bash
glab ci list --per-page 10
```

**Identify slow jobs:**
```bash
glab ci view --web  # Visual timeline of jobs
```

**Optimize based on:**
- Jobs taking longest → parallelize or optimize
- Jobs failing most → add retries or fix flakiness
- Cache hit rate → adjust cache keys

---

## Environment-Specific Configurations

### Environment Variables

**Pipeline-level:**

```yaml
variables:
  NODE_ENV: "production"
  API_BASE_URL: "https://api.example.com"
```

**Job-level:**

```yaml
deploy:staging:
  variables:
    API_BASE_URL: "https://staging-api.example.com"
  script:
    - deploy.sh
```

**Protected environments:**

Store secrets in GitLab CI/CD variables (Settings → CI/CD → Variables):
- Mark as "Protected" - only available on protected branches
- Mark as "Masked" - hidden in job logs

```yaml
deploy:production:
  script:
    - deploy.sh
  environment:
    name: production
  variables:
    DATABASE_URL: $PRODUCTION_DB_URL  # Protected variable
```

### Dynamic Environments

**Review apps:**

```yaml
review:
  stage: deploy
  script:
    - deploy-review-app.sh
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    url: https://$CI_COMMIT_REF_SLUG.review.example.com
    on_stop: stop:review
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'

stop:review:
  stage: deploy
  script:
    - cleanup-review-app.sh
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
  when: manual
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
```

### Environment Protection

```yaml
deploy:production:
  environment:
    name: production
    deployment_tier: production  # Visible in deployment boards
  rules:
    - if: '$CI_COMMIT_BRANCH == "main"'
      when: manual  # Require approval
```

**Set in GitLab UI (Settings → CI/CD → Environments):**
- Protected - only deployable by maintainers
- Deployment approvals - require manual approval before deploy

---

## Validation & Testing

Before pushing your pipeline config:

```bash
# Validate syntax
glab ci lint

# Validate specific file
glab ci lint --path .gitlab-ci-custom.yml

# Dry run (simulate without executing)
glab ci run --dry-run
```

---

## Further Reading

- [GitLab CI/CD YAML Reference](https://docs.gitlab.com/ee/ci/yaml/)
- [GitLab CI/CD Examples](https://docs.gitlab.com/ee/ci/examples/)
- [GitLab CI/CD Best Practices](https://docs.gitlab.com/ee/ci/pipelines/pipeline_efficiency.html)

**Related glab-cli-skills:**
- [glab-ci](../SKILL.md) - CLI commands for pipeline management
- [glab-job](../../glab-job/SKILL.md) - Job-specific operations
- [glab-variable](../../glab-variable/SKILL.md) - Managing CI/CD variables
- [glab-schedule](../../glab-schedule/SKILL.md) - Scheduled pipelines

### glab-ci/templates/README.md

# GitLab CI Pipeline Templates

Ready-to-use `.gitlab-ci.yml` templates for common workflows.

## Available Templates

### 1. nodejs-basic.yml

**Use for:** Simple Node.js projects with basic CI/CD needs

**Includes:**
- Dependency installation with caching
- Linting
- Testing with coverage reports
- Build step
- Manual production deployment

**Best for:**
- Small to medium Node.js applications
- Projects with straightforward deployment
- Getting started with GitLab CI

---

### 2. nodejs-multistage.yml

**Use for:** Node.js projects with multiple environments

**Includes:**
- Separate unit and integration test jobs
- Automatic staging deployment (on `develop` branch)
- Manual production deployment (on `main` branch)
- Review apps for merge requests
- Environment cleanup jobs

**Best for:**
- Production applications with staging environments
- Teams using GitFlow or similar branching strategies
- Projects requiring review apps for MR testing

---

### 3. docker-build.yml

**Use for:** Containerized applications with Docker

**Includes:**
- Docker image build and push to GitLab Container Registry
- Container testing (run tests inside image)
- Security scanning with Trivy
- Multi-tag strategy (SHA, latest, release tags)
- Kubernetes deployment examples
- Registry cleanup jobs

**Best for:**
- Microservices and containerized apps
- Kubernetes deployments
- Projects requiring image security scanning
- Docker-first development workflows

---

## Usage

### Quick Start

1. **Copy the appropriate template:**
   ```bash
   cp glab-ci/templates/nodejs-basic.yml .gitlab-ci.yml
   ```

2. **Customize for your project:**
   - Update deployment commands
   - Set environment URLs
   - Configure variables (if needed)

3. **Validate before pushing:**
   ```bash
   glab ci lint
   ```

4. **Commit and push:**
   ```bash
   git add .gitlab-ci.yml
   git commit -m "Add GitLab CI pipeline"
   git push
   ```

### Validation

Always validate your pipeline configuration before committing:

```bash
# Validate .gitlab-ci.yml in current directory
glab ci lint

# Validate a template before copying
glab ci lint --path glab-ci/templates/nodejs-multistage.yml
```

### Customization Tips

**Adjust Node.js version:**
```yaml
image: node:18-alpine  # Change to 16, 18, 20, etc.
```

**Change package manager:**
```yaml
# For yarn
- yarn install --frozen-lockfile

# For pnpm
- pnpm install --frozen-lockfile
```

**Update cache key for different lockfiles:**
```yaml
cache:
  key:
    files:
      - yarn.lock      # or pnpm-lock.yaml
```

**Configure deployment:**
```yaml
deploy:
  script:
    - npm run deploy           # Generic
    - vercel --prod            # Vercel
    - netlify deploy --prod    # Netlify
    - aws s3 sync dist/ s3://bucket  # AWS S3
```

### Environment Variables

Set required variables in GitLab:
**Settings → CI/CD → Variables**

**Common variables to configure:**
- `VERCEL_TOKEN` - For Vercel deployments
- `NETLIFY_AUTH_TOKEN` - For Netlify deployments
- `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` - For AWS
- `KUBE_CONTEXT` - For Kubernetes deployments
- `DOCKER_AUTH_CONFIG` - For private Docker registries

**Protection:**
- ✅ Mark as **Protected** for production secrets (only available on protected branches)
- ✅ Mark as **Masked** to hide in job logs

---

## Template Comparison

| Feature | nodejs-basic | nodejs-multistage | docker-build |
|---------|--------------|-------------------|--------------|
| **Complexity** | Simple | Medium | Advanced |
| **Stages** | 5 | 5 + review apps | 4 |
| **Environments** | Production only | Staging + Production | Staging + Production |
| **Testing** | Single test job | Unit + Integration | Container testing |
| **Deployment** | Manual | Auto staging, Manual prod | Auto staging, Manual prod |
| **Docker** | No | No | Yes |
| **Security Scan** | No | No | Yes (Trivy) |
| **Review Apps** | No | Yes | No |
| **Best For** | Simple apps | Multi-env apps | Containerized apps |

---

## Advanced Patterns

### Monorepo Support

Add path filters to run jobs only when specific directories change:

```yaml
test:frontend:
  script:
    - npm run test
  rules:
    - changes:
        - frontend/**/*
        - package.json

test:backend:
  script:
    - npm run test
  rules:
    - changes:
        - backend/**/*
        - package.json
```

### Matrix Builds (Multiple Node Versions)

Test across multiple Node.js versions:

```yaml
test:
  parallel:
    matrix:
      - NODE_VERSION: ["16", "18", "20"]
  image: node:${NODE_VERSION}-alpine
  script:
    - npm ci
    - npm test
```

### Scheduled Pipelines

Run nightly builds or cleanup jobs:

**Settings → CI/CD → Schedules**

Then add a rule:

```yaml
cleanup:
  script:
    - cleanup-old-artifacts.sh
  rules:
    - if: '$CI_PIPELINE_SOURCE == "schedule"'
```

---

## Troubleshooting

### Pipeline validation fails

```bash
# Check syntax errors
glab ci lint

# Common issues:
# - Indentation (YAML is whitespace-sensitive)
# - Missing required fields (script, stage)
# - Invalid stage names
```

### Cache not working

```bash
# Verify cache key matches your lockfile
cache:
  key:
    files:
      - package-lock.json  # Must match actual file

# Check cache paths exist
cache:
  paths:
    - node_modules/  # Verify this directory is created
```

### Jobs fail with "npm: command not found"

```bash
# Ensure correct base image
image: node:20-alpine  # Must be a Node.js image
```

### Artifacts not available in later jobs

```yaml
build:
  artifacts:
    paths:
      - dist/
    expire_in: 1 hour  # Extend if jobs run longer

deploy:
  needs:
    - job: build
      artifacts: true  # Explicitly download artifacts
```

---

## Related Skills

- **[glab-ci](../SKILL.md)** - CLI commands for pipeline management
- **[pipeline-best-practices.md](../references/pipeline-best-practices.md)** - Detailed configuration best practices
- **[glab-variable](../../glab-variable/SKILL.md)** - Managing CI/CD variables
- **[glab-schedule](../../glab-schedule/SKILL.md)** - Scheduled pipeline runs

---

## Further Resources

- [GitLab CI/CD YAML Reference](https://docs.gitlab.com/ee/ci/yaml/)
- [GitLab CI/CD Examples](https://docs.gitlab.com/ee/ci/examples/)
- [GitLab Pipeline Efficiency](https://docs.gitlab.com/ee/ci/pipelines/pipeline_efficiency.html)

---

**Need help?** Run `glab ci lint` to validate your config, or check the [pipeline-best-practices.md](../references/pipeline-best-practices.md) guide for detailed explanations.

### glab-cluster/SKILL.md

---
name: glab-cluster
description: Manage GitLab Kubernetes clusters and agent integrations. Use when connecting clusters, managing cluster agents, or working with Kubernetes integration. Triggers on cluster, Kubernetes, k8s, cluster agent, connect cluster.
---

# glab cluster

## Overview

```

  Manage GitLab Agents for Kubernetes and their clusters.                                                               
         
  USAGE  
         
    glab cluster <command> [command] [--flags]  
            
  COMMANDS  
            
    agent <command> [command] [--flags]  Manage GitLab Agents for Kubernetes.
    graph [--flags]                      Queries the Kubernetes object graph, using the GitLab Agent for Kubernetes. (EXPERIMENTAL)
         
  FLAGS  
         
    -h --help                            Show help for this command.
    -R --repo                            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab cluster --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-cluster/references/commands.md

# glab cluster help

> Help output captured from `glab cluster --help`.

```

  Manage GitLab Agents for Kubernetes and their clusters.                                                               
         
  USAGE  
         
    glab cluster <command> [command] [--flags]  
            
  COMMANDS  
            
    agent <command> [command] [--flags]  Manage GitLab Agents for Kubernetes.
    graph [--flags]                      Queries the Kubernetes object graph, using the GitLab Agent for Kubernetes. (EXPERIMENTAL)
         
  FLAGS  
         
    -h --help                            Show help for this command.
    -R --repo                            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## cluster agent

```

  Manage GitLab Agents for Kubernetes.                                                                                  
         
  USAGE  
         
    glab cluster agent <command> [command] [--flags]  
            
  COMMANDS  
            
    bootstrap agent-name [--flags]             Bootstrap a GitLab Agent for Kubernetes in a project.
    check_manifest_usage [--flags]             Check agent configuration files for built-in GitOps manifests usage. (EXPERIMENTAL)
    get-token [--flags]                        Create and return a k8s_proxy-scoped personal access token to authenticate with a GitLab Agents for Kubernetes.
    list [--flags]                             List GitLab Agents for Kubernetes in a project.
    token <command> [command] [--flags]        Manage GitLab Agents for Kubernetes tokens.
    token-cache <command> [command] [--flags]  Manage cached GitLab Agent tokens.
    update-kubeconfig [--flags]                Update selected kubeconfig.
         
  FLAGS  
         
    -h --help                                  Show help for this command.
    -R --repo                                  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## cluster graph

``` 
panic: runtime error: index out of range [0] with length 0

Note: `glab cluster graph --help` currently panics in this version of glab. The output above is the raw error from the help command.
```


### glab-completion/SKILL.md

---
name: glab-completion
description: Generate shell completion scripts for bash, zsh, fish, or PowerShell. Use when setting up glab autocompletion for your shell. Triggers on completion, autocomplete, shell completion, tab completion.
---

# glab completion

## Overview

```

  This command outputs code meant to be saved to a file, or immediately                                                 
  evaluated by an interactive shell. To load completions:                                                               
                                                                                                                        
  ### Bash                                                                                                              
                                                                                                                        
  To load completions in your current shell session:                                                                    
                                                                                                                        
  ```shell                                                                                                              
  source <(glab completion -s bash)                                                                                     
  ```                                                                                                                   
                                                                                                                        
  To load completions for every new session, run this command one time:                                                 
                                                                                                                        
  #### Linux                                                                                                            
                                                                                                                        
  ```shell                                                                                                              
  glab completion -s bash > /etc/bash_completion.d/glab                                                                 
  ```                                                                                                                   
                                                                                                                        
  #### macOS                                                                                                            
                                                                                                                        
  ```shell                                                                                                              
  glab completion -s bash > /usr/local/etc/bash_completion.d/glab                                                       
  ```                                                                                                                   
                                                                                                                        
  ### Zsh                                                                                                               
                                                                                                                        
  If shell completion is not already enabled in your environment you must                                               
  enable it. Run this command one time:                                                                                 
                                                                                                                        
  ```shell                                                                                                              
  echo "autoload -U compinit; compinit" >> ~/.zshrc                                                                     
  ```                                                                                                                   
                                                                                                                        
  To load completions in your current shell session:                                                                    
                                                                                                                        
  ```shell                                                                                                              
  source <(glab completion -s zsh); compdef _glab glab                                                                  
  ```                                                                                                                   
                                                                                                                        
  To load completions for every new session, run this command one time:                                                 
                                                                                                                        
  #### Linux                                                                                                            
                                                                                                                        
  ```shell                                                                                                              
  glab completion -s zsh > "${fpath[1]}/_glab"                                                                          
  ```                                                                                                                   
                                                                                                                        
  #### macOS                                                                                                            
                                                                                                                        
  For older versions of macOS, you might need this command:                                                             
                                                                                                                        
  ```shell                                                                                                              
  glab completion -s zsh > /usr/local/share/zsh/site-functions/_glab                                                    
  ```                                                                                                                   
                                                                                                                        
  The Homebrew version of glab should install completions automatically.                                                
                                                                                                                        
  ### fish                                                                                                              
                                                                                                                        
  To load completions in your current shell session:                                                                    
                                                                                                                        
  ```shell                                                                                                              
  glab completion -s fish | source                                                                                      
  ```                                                                                                                   
                                                                                                                        
  To load completions for every new session, run this command one time:                                                 
                                                                                                                        
  ```shell                                                                                                              
  glab completion -s fish > ~/.config/fish/completions/glab.fish                                                        
  ```                                                                                                                   
                                                                                                                        
  ### PowerShell                                                                                                        
                                                                                                                        
  To load completions in your current shell session:                                                                    
                                                                                                                        
  ```shell                                                                                                              
  glab completion -s powershell | Out-String | Invoke-Expression                                                        
  ```                                                                                                                   
                                                                                                                        
  To load completions for every new session, add the output of the above command                                        
  to your PowerShell profile.                                                                                           
                                                                                                                        
  When installing glab through a package manager, however, you might not need                                           
  more shell configuration to support completions.                                                                      
  For Homebrew, see [brew shell completion](https://docs.brew.sh/Shell-Completion)                                      
                                                                                                                        
         
  USAGE  
         
    glab completion [--flags]  
         
  FLAGS  
         
    -h --help   Show help for this command.
    --no-desc   Do not include shell completion description.
    -s --shell  Shell type: bash, zsh, fish, powershell. (bash)
```

## Quick start

```bash
glab completion --help
```

## Subcommands

This command has no subcommands.

### glab-config/SKILL.md

---
name: glab-config
description: Manage glab CLI configuration settings including defaults, preferences, and per-host settings. Use when configuring glab behavior, setting defaults, or viewing current configuration. Triggers on config, configuration, settings, glab settings, set default.
---

# glab config

## Overview

```

  Manage key/value strings.                                                                                             
                                                                                                                        
  Current respected settings:                                                                                           
                                                                                                                        
  - browser: If unset, uses the default browser. Override with environment variable $BROWSER.                           
  - check_update: If true, notifies of new versions of glab. Defaults to true. Override with environment variable       
  $GLAB_CHECK_UPDATE.                                                                                                   
  - display_hyperlinks: If true, and using a TTY, outputs hyperlinks for issues and merge request lists. Defaults to    
  false.                                                                                                                
  - editor: If unset, uses the default editor. Override with environment variable $EDITOR.                              
  - glab_pager: Your desired pager command to use, such as 'less -R'.                                                   
  - glamour_style: Your desired Markdown renderer style. Options are dark, light, notty. Custom styles are available    
  using [glamour](https://github.com/charmbracelet/glamour#styles).                                                     
  - host: If unset, defaults to `https://gitlab.com`.                                                                   
  - token: Your GitLab access token. Defaults to environment variables.                                                 
  - visual: Takes precedence over 'editor'. If unset, uses the default editor. Override with environment variable       
  $VISUAL.                                                                                                              
                                                                                                                        
         
  USAGE  
         
    glab config [command] [--flags]  
            
  COMMANDS  
            
    edit [--flags]               Opens the glab configuration file.
    get <key> [--flags]          Prints the value of a given configuration key.
    set <key> <value> [--flags]  Updates configuration with the value of a given key.
         
  FLAGS  
         
    -g --global                  Use global config file.
    -h --help                    Show help for this command.
```

## Quick start

```bash
glab config --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-config/references/commands.md

# glab config help

> Help output captured from `glab config --help`.

```

  Manage key/value strings.                                                                                             
                                                                                                                        
  Current respected settings:                                                                                           
                                                                                                                        
  - browser: If unset, uses the default browser. Override with environment variable $BROWSER.                           
  - check_update: If true, notifies of new versions of glab. Defaults to true. Override with environment variable       
  $GLAB_CHECK_UPDATE.                                                                                                   
  - display_hyperlinks: If true, and using a TTY, outputs hyperlinks for issues and merge request lists. Defaults to    
  false.                                                                                                                
  - editor: If unset, uses the default editor. Override with environment variable $EDITOR.                              
  - glab_pager: Your desired pager command to use, such as 'less -R'.                                                   
  - glamour_style: Your desired Markdown renderer style. Options are dark, light, notty. Custom styles are available    
  using [glamour](https://github.com/charmbracelet/glamour#styles).                                                     
  - host: If unset, defaults to `https://gitlab.com`.                                                                   
  - token: Your GitLab access token. Defaults to environment variables.                                                 
  - visual: Takes precedence over 'editor'. If unset, uses the default editor. Override with environment variable       
  $VISUAL.                                                                                                              
                                                                                                                        
         
  USAGE  
         
    glab config [command] [--flags]  
            
  COMMANDS  
            
    edit [--flags]               Opens the glab configuration file.
    get <key> [--flags]          Prints the value of a given configuration key.
    set <key> <value> [--flags]  Updates configuration with the value of a given key.
         
  FLAGS  
         
    -g --global                  Use global config file.
    -h --help                    Show help for this command.
```

## config edit

```

  Opens the glab configuration file.                                                                                    
  The command uses the following order when choosing the editor to use:                                                 
                                                                                                                        
  1. 'glab_editor' field in the configuration file                                                                      
  2. 'VISUAL' environment variable                                                                                      
  3. 'EDITOR' environment variable                                                                                      
                                                                                                                        
         
  USAGE  
         
    glab config edit [--flags]                                        
            
  EXAMPLES  
            
    Open the configuration file with the default editor               
    - glab config edit                                                
                                                                      
    Open the configuration file with vim                              
    - EDITOR=vim glab config edit                                     
                                                                      
    Set vim to be used for all future 'glab config edit' invocations  
    - glab config set editor vim                                      
    - glab config edit                                                
                                                                      
    Open the local configuration file with the default editor         
    - glab config edit -l                                             
         
  FLAGS  
         
    -h --help   Show help for this command.
    -l --local  Open '.git/glab-cli/config.yml' file instead of the global '~/.config/glab-cli/config.yml' file.
```

## config get

```

  Prints the value of a given configuration key.                                                                        
         
  USAGE  
         
    glab config get <key> [--flags]  
            
  EXAMPLES  
            
    $ glab config get editor         
    > vim                            
                                     
    $ glab config get glamour_style  
    > notty                          
         
  FLAGS  
         
    -g --global  Read from global config file (~/.config/glab-cli/config.yml). (default checks 'Environment variables → Local → Global')
    -h --help    Show help for this command.
    --host       Get per-host setting.
```

## config set

```

  Update the configuration by setting a key to a value.                                                                 
  Use 'glab config set --global' to set a global config.                                                                
  Specifying the '--host' flag also saves in the global configuration file.                                             
                                                                                                                        
         
  USAGE  
         
    glab config set <key> <value> [--flags]          
            
  EXAMPLES  
            
    - glab config set editor vim                     
    - glab config set token xxxxx --host gitlab.com  
    - glab config set check_update false --global    
         
  FLAGS  
         
    -g --global  Write to global '~/.config/glab-cli/config.yml' file rather than the repository's '.git/glab-cli/config.yml' file.
    -h --help    Show help for this command.
    --host       Set per-host setting.
```


### glab-deploy-key/SKILL.md

---
name: glab-deploy-key
description: Manage SSH deploy keys for GitLab projects including add, list, and delete operations. Use when setting up deploy keys for CI/CD, managing read-only access, or configuring deployment authentication. Triggers on deploy key, SSH key, deployment key, read-only access.
---

# glab deploy-key

## Overview

```

  Manage deploy keys.                                                                                                   
         
  USAGE  
         
    glab deploy-key <command> [command] [--flags]  
            
  COMMANDS  
            
    add [key-file] [--flags]  Add a deploy key to a GitLab project.
    delete <key-id>           Deletes a single deploy key specified by the ID.
    get <key-id>              Returns a single deploy key specified by the ID.
    list [--flags]            Get a list of deploy keys for the current project.
         
  FLAGS  
         
    -h --help                 Show help for this command.
    -R --repo                 Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab deploy-key --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-deploy-key/references/commands.md

# glab deploy-key help

> Help output captured from `glab deploy-key --help`.

```

  Manage deploy keys.                                                                                                   
         
  USAGE  
         
    glab deploy-key <command> [command] [--flags]  
            
  COMMANDS  
            
    add [key-file] [--flags]  Add a deploy key to a GitLab project.
    delete <key-id>           Deletes a single deploy key specified by the ID.
    get <key-id>              Returns a single deploy key specified by the ID.
    list [--flags]            Get a list of deploy keys for the current project.
         
  FLAGS  
         
    -h --help                 Show help for this command.
    -R --repo                 Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## deploy-key add

```

  Creates a new deploy key.                                                                                             
                                                                                                                        
  Requires the '--title' flag.                                                                                          
                                                                                                                        
         
  USAGE  
         
    glab deploy-key add [key-file] [--flags]                                         
            
  EXAMPLES  
            
    # Read deploy key from stdin and upload.                                         
    $ glab deploy-key add -t "my title"                                              
                                                                                     
    # Read deploy key from specified key file and upload                             
    $ cat ~/.ssh/id_ed25519.pub | glab deploy-key add --title='test' -               
                                                                                     
    # Read deploy key from specified key file, upload and set "can push" attribute.  
    $ glab deploy-key add ~/.ssh/id_ed25519.pub -t "my title" --can-push true        
         
  FLAGS  
         
    -c --can-push    If true, deploy keys can be used for pushing code to the repository.
    -e --expires-at  The expiration date of the deploy key, using the ISO-8601 format: YYYY-MM-DDTHH:MM:SSZ.
    -h --help        Show help for this command.
    -R --repo        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -t --title       New deploy key's title.
```

## deploy-key delete

```

  Deletes a single deploy key specified by the ID.                                                                      
         
  USAGE  
         
    glab deploy-key delete <key-id> [--flags]  
            
  EXAMPLES  
            
    # Delete SSH key with ID as argument       
    $ glab deploy-key delete 1234              
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## deploy-key get

```

  Returns a single deploy key specified by the ID.                                                                      
         
  USAGE  
         
    glab deploy-key get <key-id> [--flags]  
            
  EXAMPLES  
            
    # Get deploy key with ID as argument    
    $ glab deploy-key get 1234              
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## deploy-key list

```

  Get a list of deploy keys for the current project.                                                                    
         
  USAGE  
         
    glab deploy-key list [--flags]  
            
  EXAMPLES  
            
    - glab deploy-key list          
         
  FLAGS  
         
    -h --help      Show help for this command.
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --show-id      Shows IDs of deploy keys.
```


### glab-duo/SKILL.md

---
name: glab-duo
description: Interact with GitLab Duo AI assistant for code suggestions and chat. Use when accessing AI-powered code assistance, getting code suggestions, or chatting with GitLab Duo. Triggers on Duo, AI assistant, code suggestions, AI chat.
---

# glab duo

## Overview

```

  Work with GitLab Duo, our AI-native assistant for the command line.                                                   
                                                                                                                        
  GitLab Duo for the CLI integrates AI capabilities directly into your terminal                                         
  workflow. It helps you retrieve forgotten Git commands and offers guidance on                                         
  Git operations. You can accomplish specific tasks without switching contexts.                                         
                                                                                                                        
         
  USAGE  
         
    glab duo <command> prompt [command] [--flags]  
            
  COMMANDS  
            
    ask <prompt> [--flags]  Generate Git commands from natural language.
         
  FLAGS  
         
    -h --help               Show help for this command.
```

## Quick start

```bash
glab duo --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-duo/references/commands.md

# glab duo help

> Help output captured from `glab duo --help`.

```

  Work with GitLab Duo, our AI-native assistant for the command line.                                                   
                                                                                                                        
  GitLab Duo for the CLI integrates AI capabilities directly into your terminal                                         
  workflow. It helps you retrieve forgotten Git commands and offers guidance on                                         
  Git operations. You can accomplish specific tasks without switching contexts.                                         
                                                                                                                        
         
  USAGE  
         
    glab duo <command> prompt [command] [--flags]  
            
  COMMANDS  
            
    ask <prompt> [--flags]  Generate Git commands from natural language.
         
  FLAGS  
         
    -h --help               Show help for this command.
```

## duo ask

```

  Generate Git commands from natural language using AI assistance.                                                      
                                                                                                                        
  Describe what you want to do in plain language, and GitLab Duo suggests the                                           
  appropriate Git commands. The AI provides both the commands and an explanation.                                       
                                                                                                                        
  After you receive the suggested commands, you can execute them directly from                                          
  the CLI. You must confirm each command before it runs.                                                                
                                                                                                                        
  Use this command to:                                                                                                  
                                                                                                                        
  - Retrieve forgotten Git commands.                                                                                    
  - Learn how to accomplish specific Git operations.                                                                    
  - Get guidance on complex Git workflows.                                                                              
  - Reduce context switching during development.                                                                        
                                                                                                                        
         
  USAGE  
         
    glab duo ask <prompt> [--flags]                                                                                   
            
  EXAMPLES  
            
    $ glab duo ask list last 10 commit titles                                                                         
    > A list of Git commands to show the titles of the latest 10 commits with an explanation and an option to execu…  
                                                                                                                      
    $ glab duo ask how do I undo my last commit                                                                       
    > Suggestions for undoing the last commit with explanations of different approaches.                              
                                                                                                                      
    $ glab duo ask show me files changed in the last commit                                                           
    > Commands to display files modified in the most recent commit.                                                   
         
  FLAGS  
         
    --git      Ask a question about Git. (true)
    -h --help  Show help for this command.
```


### glab-gpg-key/SKILL.md

---
name: glab-gpg-key
description: Manage GPG keys for commit signing including add, list, and delete operations. Use when setting up commit signing, managing GPG keys, or verifying signed commits. Triggers on GPG key, commit signing, signed commits, verify commits.
---

# glab gpg-key

## Overview

```

  Manage GPG keys registered with your GitLab account.                                                                  
         
  USAGE  
         
    glab gpg-key <command> [command] [--flags]  
            
  COMMANDS  
            
    add [key-file]   Add a GPG key to your GitLab account.
    delete <key-id>  Deletes a single GPG key specified by the ID.
    get <key-id>     Returns a single GPG key specified by the ID.
    list [--flags]   Get a list of GPG keys for the currently authenticated user.
         
  FLAGS  
         
    -h --help        Show help for this command.
    -R --repo        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab gpg-key --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-gpg-key/references/commands.md

# glab gpg-key help

> Help output captured from `glab gpg-key --help`.

```

  Manage GPG keys registered with your GitLab account.                                                                  
         
  USAGE  
         
    glab gpg-key <command> [command] [--flags]  
            
  COMMANDS  
            
    add [key-file]   Add a GPG key to your GitLab account.
    delete <key-id>  Deletes a single GPG key specified by the ID.
    get <key-id>     Returns a single GPG key specified by the ID.
    list [--flags]   Get a list of GPG keys for the currently authenticated user.
         
  FLAGS  
         
    -h --help        Show help for this command.
    -R --repo        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## gpg-key add

```

  Creates a new GPG key owned by the currently authenticated user.                                                      
                                                                                                                        
         
  USAGE  
         
    glab gpg-key add [key-file] [--flags]               
            
  EXAMPLES  
            
    # Read GPG key from stdin and upload.               
    $ glab gpg-key add                                  
                                                        
    # Read GPG key from specified key file and upload.  
    $ glab gpg-key add ~/.gnupg/pubkey.asc              
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## gpg-key delete

```

  Deletes a single GPG key specified by the ID.                                                                         
         
  USAGE  
         
    glab gpg-key delete <key-id> [--flags]  
            
  EXAMPLES  
            
    # Delete GPG key with ID as argument    
    $ glab gpg-key delete 7750633           
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## gpg-key get

```

  Returns a single GPG key specified by the ID.                                                                         
         
  USAGE  
         
    glab gpg-key get <key-id> [--flags]  
            
  EXAMPLES  
            
    # Get GPG key with ID as argument    
    $ glab gpg-key get 7750633           
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## gpg-key list

```

  Get a list of GPG keys for the currently authenticated user.                                                          
         
  USAGE  
         
    glab gpg-key list [--flags]  
            
  EXAMPLES  
            
    $ glab gpg-key list          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --show-id  Shows IDs of GPG keys.
```


### glab-help/SKILL.md

---
name: glab-help
description: Display help information for glab commands and subcommands. Use when learning glab commands, viewing command syntax, or getting usage examples. Triggers on help, command help, usage, glab help.
---

# glab help

## Overview

```

  Help provides help for any command in the application.                                                                
  Simply type glab help [path to command] for full details.                                                             
         
  USAGE  
         
    glab help [command] [--flags]  
         
  FLAGS  
         
    -h --help  Show help for this command.
```

## Quick start

```bash
glab help --help
```

## Subcommands

This command has no subcommands.

### glab-incident/SKILL.md

---
name: glab-incident
description: Manage GitLab incidents for issue tracking and incident management. Use when creating incidents, managing incident response, or linking incidents to issues. Triggers on incident, incident management, create incident, incident response.
---

# glab incident

## Overview

```

  Work with GitLab incidents.                                                                                           
         
  USAGE  
         
    glab incident [command] [--flags]  
            
  EXAMPLES  
            
    $ glab incident list               
            
  COMMANDS  
            
    close [<id> | <url>] [--flags]   Close an incident.
    list [--flags]                   List project incidents.
    note <incident-id> [--flags]     Comment on an incident in GitLab.
    reopen [<id> | <url>] [--flags]  Reopen a resolved incident.
    subscribe <id>                   Subscribe to an incident.
    unsubscribe <id>                 Unsubscribe from an incident.
    view <id> [--flags]              Display the title, body, and other information about an incident.
         
  FLAGS  
         
    -h --help                        Show help for this command.
    -R --repo                        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab incident --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-incident/references/commands.md

# glab incident help

> Help output captured from `glab incident --help`.

```

  Work with GitLab incidents.                                                                                           
         
  USAGE  
         
    glab incident [command] [--flags]  
            
  EXAMPLES  
            
    $ glab incident list               
            
  COMMANDS  
            
    close [<id> | <url>] [--flags]   Close an incident.
    list [--flags]                   List project incidents.
    note <incident-id> [--flags]     Comment on an incident in GitLab.
    reopen [<id> | <url>] [--flags]  Reopen a resolved incident.
    subscribe <id>                   Subscribe to an incident.
    unsubscribe <id>                 Unsubscribe from an incident.
    view <id> [--flags]              Display the title, body, and other information about an incident.
         
  FLAGS  
         
    -h --help                        Show help for this command.
    -R --repo                        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## incident close

```

  Close an incident.                                                                                                    
         
  USAGE  
         
    glab incident close [<id> | <url>] [--flags]                                   
            
  EXAMPLES  
            
    $ glab incident close 123                                                      
    $ glab incident close https://gitlab.com/NAMESPACE/REPO/-/issues/incident/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## incident list

```

  List project incidents.                                                                                               
         
  USAGE  
         
    glab incident list [--flags]                             
            
  EXAMPLES  
            
    $ glab incident list --all                               
    $ glab incident ls --all                                 
    $ glab incident list --assignee=@me                      
    $ glab incident list --milestone release-2.0.0 --opened  
         
  FLAGS  
         
    -A --all            Get all incidents.
    -a --assignee       Filter incident by assignee <username>.
    --author            Filter incident by author <username>.
    -c --closed         Get only closed incidents.
    -C --confidential   Filter by confidential incidents.
    -e --epic           List issues belonging to a given epic (requires --group, no pagination support).
    -g --group          Select a group or subgroup. Ignored if a repo argument is set.
    -h --help           Show help for this command.
    --in                Search in: title, description. (title,description)
    -l --label          Filter incident by label <name>. Multiple labels can be comma-separated or specified by repeating the flag.
    -m --milestone      Filter incident by milestone <id>.
    --not-assignee      Filter incident by not being assigned to <username>.
    --not-author        Filter incident by not being by author(s) <username>.
    --not-label         Filter incident by lack of label <name>. Multiple labels can be comma-separated or specified by repeating the flag.
    --order             Order incident by <field>. Order options: created_at, updated_at, priority, due_date, relative_position, label_priority, milestone_due, popularity, weight. (created_at)
    -O --output         Options: 'text' or 'json'. (text)
    -F --output-format  Options: 'details', 'ids', 'urls'. (details)
    -p --page           Page number. (1)
    -P --per-page       Number of items to list per page. (30)
    -R --repo           Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --search            Search <string> in the fields defined by '--in'.
    -s --sort           Sort direction for --order field: asc or desc. (desc)
```

## incident note

```

  Comment on an incident in GitLab.                                                                                     
         
  USAGE  
         
    glab incident note <incident-id> [--flags]  
         
  FLAGS  
         
    -h --help     Show help for this command.
    -m --message  Message text.
    -R --repo     Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## incident reopen

```

  Reopen a resolved incident.                                                                                           
         
  USAGE  
         
    glab incident reopen [<id> | <url>] [--flags]                                   
            
  EXAMPLES  
            
    $ glab incident reopen 123                                                      
    $ glab incident open 123                                                        
    $ glab incident reopen https://gitlab.com/NAMESPACE/REPO/-/issues/incident/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## incident subscribe

```

  Subscribe to an incident.                                                                                             
         
  USAGE  
         
    glab incident subscribe <id> [--flags]                                         
            
  EXAMPLES  
            
    $ glab incident subscribe 123                                                  
    $ glab incident sub 123                                                        
    $ glab incident subscribe https://gitlab.com/OWNER/REPO/-/issues/incident/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## incident unsubscribe

```

  Unsubscribe from an incident.                                                                                         
         
  USAGE  
         
    glab incident unsubscribe <id> [--flags]                                         
            
  EXAMPLES  
            
    $ glab incident unsubscribe 123                                                  
    $ glab incident unsub 123                                                        
    $ glab incident unsubscribe https://gitlab.com/OWNER/REPO/-/issues/incident/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## incident view

```

  Display the title, body, and other information about an incident.                                                     
         
  USAGE  
         
    glab incident view <id> [--flags]                                             
            
  EXAMPLES  
            
    $ glab incident view 123                                                      
    $ glab incident show 123                                                      
    $ glab incident view --web 123                                                
    $ glab incident view --comments 123                                           
    $ glab incident view https://gitlab.com/NAMESPACE/REPO/-/issues/incident/123  
         
  FLAGS  
         
    -c --comments     Show incident comments and activities.
    -h --help         Show help for this command.
    -F --output       Format output as: text, json. (text)
    -p --page         Page number. (1)
    -P --per-page     Number of items to list per page. (20)
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --system-logs  Show system activities and logs.
    -w --web          Open incident in a browser. Uses the default browser, or the browser specified in the $BROWSER variable.
```


### glab-issue/SKILL.md

---
name: glab-issue
description: Create, view, update, and manage GitLab issues. Use when working with issue tracking, bug reports, feature requests, or task management. Operations include creating issues, listing with filters, viewing details, adding comments/notes, updating labels/assignees/milestones, closing/reopening, and board management. Triggers on issue, bug, task, ticket, feature request, list issues, create issue.
---

# glab issue

Create, view, update, and manage GitLab issues.

## Quick start

```bash
# Create an issue
glab issue create --title "Fix login bug" --label bug

# List open issues
glab issue list --state opened

# View issue details
glab issue view 123

# Add comment
glab issue note 123 -m "Working on this now"

# Close issue
glab issue close 123
```

## Common workflows

### Bug reporting workflow

1. **Create bug issue:**
   ```bash
   glab issue create \
     --title "Login fails with 500 error" \
     --label bug \
     --label priority::high \
     --assignee @dev-lead
   ```

2. **Add reproduction steps:**
   ```bash
   glab issue note 456 -m "Steps to reproduce:
   1. Navigate to /login
   2. Enter valid credentials
   3. Click submit
   Expected: Dashboard loads
   Actual: 500 error"
   ```

### Issue triage

1. **List untriaged issues:**
   ```bash
   glab issue list --label needs-triage --state opened
   ```

2. **Update labels and assignee:**
   ```bash
   glab issue update 789 \
     --label backend,priority::medium \
     --assignee @backend-team \
     --milestone "Sprint 23"
   ```

3. **Remove triage label:**
   ```bash
   glab issue update 789 --unlabel needs-triage
   ```

**Batch labeling:**

For applying labels to multiple issues at once:
```bash
scripts/batch-label-issues.sh "priority::high" 100 101 102
scripts/batch-label-issues.sh bug 200 201 202 203
```

### Sprint planning

**View current sprint issues:**
```bash
glab issue list --milestone "Sprint 23" --assignee @me
```

**Add to sprint:**
```bash
glab issue update 456 --milestone "Sprint 23"
```

**Board view:**
```bash
glab issue board view
```

### Linking issues to work

**Create MR for issue:**
```bash
glab mr for 456  # Creates MR that closes issue #456
```

**Automated workflow (create branch + draft MR):**
```bash
scripts/create-mr-from-issue.sh 456 --create-mr
```

This automatically: creates branch from issue title → empty commit → pushes → creates draft MR.

**Close via commit/MR:**
```bash
git commit -m "Fix login bug

Closes #456"
```

## Related Skills

**Creating MRs from issues:**
- See `glab-mr` for merge request operations
- Use `glab mr for <issue-id>` to create MR that closes issue
- Script: `scripts/create-mr-from-issue.sh` automates branch creation + draft MR

**Label management:**
- See `glab-label` for creating and managing labels
- Script: `scripts/batch-label-issues.sh` for bulk labeling operations

**Project planning:**
- See `glab-milestone` for release planning
- See `glab-iteration` for sprint/iteration management

## Command reference

For complete command documentation and all flags, see [references/commands.md](references/commands.md).

**Available commands:**
- `create` - Create new issue
- `list` - List issues with filters
- `view` - Display issue details
- `note` - Add comment to issue
- `update` - Update title, labels, assignees, milestone
- `close` - Close issue
- `reopen` - Reopen closed issue
- `delete` - Delete issue
- `subscribe` / `unsubscribe` - Manage notifications
- `board` - Work with issue boards

### glab-issue/references/commands.md

# glab issue help

> Help output captured from `glab issue --help`.

```

  Work with GitLab issues.                                                                                              
         
  USAGE  
         
    glab issue [command] [--flags]                                         
            
  EXAMPLES  
            
    $ glab issue list                                                      
    $ glab issue create --label --confidential                             
    $ glab issue view --web 123                                            
    $ glab issue note -m "closing because !123 was merged" <issue number>  
            
  COMMANDS  
            
    board [command] [--flags]        Work with GitLab issue boards in the given project.
    close [<id> | <url>] [--flags]   Close an issue.
    create [--flags]                 Create an issue.
    delete <id>                      Delete an issue.
    list [--flags]                   List project issues.
    note <issue-id> [--flags]        Comment on an issue in GitLab.
    reopen [<id> | <url>] [--flags]  Reopen a closed issue.
    subscribe <id>                   Subscribe to an issue.
    unsubscribe <id>                 Unsubscribe from an issue.
    update <id> [--flags]            Update issue
    view <id> [--flags]              Display the title, body, and other information about an issue.
         
  FLAGS  
         
    -h --help                        Show help for this command.
    -R --repo                        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## issue board

```

  Work with GitLab issue boards in the given project.                                                                   
         
  USAGE  
         
    glab issue board [command] [--flags]  
            
  COMMANDS  
            
    create [--flags]  Create a project issue board.
    view [--flags]    View project issue board.
         
  FLAGS  
         
    -h --help         Show help for this command.
    -R --repo         Select another repository using the OWNER/REPO format or the project ID. Supports group namespaces.
```

## issue close

```

  Close an issue.                                                                                                       
         
  USAGE  
         
    glab issue close [<id> | <url>] [--flags]                          
            
  EXAMPLES  
            
    $ glab issue close 123                                             
    $ glab issue close https://gitlab.com/NAMESPACE/REPO/-/issues/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## issue create

```

  Create an issue.                                                                                                      
         
  USAGE  
         
    glab issue create [--flags]                                                              
            
  EXAMPLES  
            
    $ glab issue create                                                                      
    $ glab issue new                                                                         
    $ glab issue create -m release-2.0.0 -t "we need this feature" --label important         
    $ glab issue new -t "Fix CVE-YYYY-XXXX" -l security --linked-mr 123                      
    $ glab issue create -m release-1.0.1 -t "security fix" --label security --web --recover  
         
  FLAGS  
         
    -a --assignee       Assign issue to people by their `usernames`. Multiple usernames can be comma-separated or specified by repeating the flag.
    -c --confidential   Set an issue to be confidential. (default false)
    -d --description    Issue description. Set to "-" to open an editor.
    --due-date          A date in 'YYYY-MM-DD' format.
    --epic              Id of the epic to add the issue to.
    -h --help           Show help for this command.
    -l --label          Add label by name. Multiple labels can be comma-separated or specified by repeating the flag.
    --link-type         Type for the issue link (relates_to)
    --linked-issues     The IIDs of issues that this issue links to. Multiple IIDs can be comma-separated or specified by repeating the flag.
    --linked-mr         The IID of a merge request in which to resolve all issues.
    -m --milestone      The global ID or title of a milestone to assign.
    --no-editor         Don't open editor to enter a description. If set to true, uses prompt. (default false)
    --recover           Save the options to a file if the issue fails to be created. If the file exists, the options will be loaded from the recovery file. (EXPERIMENTAL)
    -R --repo           Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -e --time-estimate  Set time estimate for the issue.
    -s --time-spent     Set time spent for the issue.
    -t --title          Issue title.
    --web               Continue issue creation with web interface.
    -w --weight         Issue weight. Valid values are greater than or equal to 0.
    -y --yes            Don't prompt for confirmation to submit the issue.
```

## issue delete

```

  Delete an issue.                                                                                                      
         
  USAGE  
         
    glab issue delete <id> [--flags]                                    
            
  EXAMPLES  
            
    $ glab issue delete 123                                             
    $ glab issue del 123                                                
    $ glab issue delete https://gitlab.com/profclems/glab/-/issues/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## issue list

```

  List project issues.                                                                                                  
         
  USAGE  
         
    glab issue list [--flags]                             
            
  EXAMPLES  
            
    $ glab issue list --all                               
    $ glab issue ls --all                                 
    $ glab issue list --assignee=@me                      
    $ glab issue list --milestone release-2.0.0 --opened  
         
  FLAGS  
         
    -A --all            Get all issues.
    -a --assignee       Filter issue by assignee <username>.
    --author            Filter issue by author <username>.
    -c --closed         Get only closed issues.
    -C --confidential   Filter by confidential issues.
    -e --epic           List issues belonging to a given epic (requires --group, no pagination support).
    -g --group          Select a group or subgroup. Ignored if a repo argument is set.
    -h --help           Show help for this command.
    --in                Search in: title, description. (title,description)
    -t --issue-type     Filter issue by its type. Options: issue, incident, test_case.
    -i --iteration      Filter issue by iteration <id>.
    -l --label          Filter issue by label <name>. Multiple labels can be comma-separated or specified by repeating the flag.
    -m --milestone      Filter issue by milestone <id>.
    --not-assignee      Filter issue by not being assigned to <username>.
    --not-author        Filter issue by not being by author(s) <username>.
    --not-label         Filter issue by lack of label <name>. Multiple labels can be comma-separated or specified by repeating the flag.
    --order             Order issue by <field>. Order options: created_at, updated_at, priority, due_date, relative_position, label_priority, milestone_due, popularity, weight. (created_at)
    -O --output         Options: 'text' or 'json'. (text)
    -F --output-format  Options: 'details', 'ids', 'urls'. (details)
    -p --page           Page number. (1)
    -P --per-page       Number of items to list per page. (30)
    -R --repo           Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --search            Search <string> in the fields defined by '--in'.
    -s --sort           Sort direction for --order field: asc or desc. (desc)
```

## issue note

```

  Comment on an issue in GitLab.                                                                                        
         
  USAGE  
         
    glab issue note <issue-id> [--flags]  
         
  FLAGS  
         
    -h --help     Show help for this command.
    -m --message  Message text.
    -R --repo     Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## issue reopen

```

  Reopen a closed issue.                                                                                                
         
  USAGE  
         
    glab issue reopen [<id> | <url>] [--flags]                          
            
  EXAMPLES  
            
    $ glab issue reopen 123                                             
    $ glab issue open 123                                               
    $ glab issue reopen https://gitlab.com/NAMESPACE/REPO/-/issues/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## issue subscribe

```

  Subscribe to an issue.                                                                                                
         
  USAGE  
         
    glab issue subscribe <id> [--flags]                                
            
  EXAMPLES  
            
    $ glab issue subscribe 123                                         
    $ glab issue sub 123                                               
    $ glab issue subscribe https://gitlab.com/OWNER/REPO/-/issues/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## issue unsubscribe

```

  Unsubscribe from an issue.                                                                                            
         
  USAGE  
         
    glab issue unsubscribe <id> [--flags]                                
            
  EXAMPLES  
            
    $ glab issue unsubscribe 123                                         
    $ glab issue unsub 123                                               
    $ glab issue unsubscribe https://gitlab.com/OWNER/REPO/-/issues/123  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## issue update

```

  Update issue                                                                                                          
         
  USAGE  
         
    glab issue update <id> [--flags]          
            
  EXAMPLES  
            
    $ glab issue update 42 --label ui,ux      
    $ glab issue update 42 --unlabel working  
         
  FLAGS  
         
    -a --assignee        Assign users by username. Prefix with '!' or '-' to remove from existing assignees, or '+' to add new. Otherwise, replace existing assignees with these users. Multiple usernames can be comma-separated or specified by repeating the flag.
    -c --confidential    Make issue confidential
    -d --description     Issue description. Set to "-" to open an editor.
    --due-date           A date in 'YYYY-MM-DD' format.
    -h --help            Show help for this command.
    -l --label           Add labels.
    --lock-discussion    Lock discussion on issue.
    -m --milestone       Title of the milestone to assign Set to "" or 0 to unassign.
    -p --public          Make issue public.
    -R --repo            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -t --title           Title of issue.
    --unassign           Unassign all users.
    -u --unlabel         Remove labels.
    --unlock-discussion  Unlock discussion on issue.
    -w --weight          Set weight of the issue.
```

## issue view

```

  Display the title, body, and other information about an issue.                                                        
         
  USAGE  
         
    glab issue view <id> [--flags]                                    
            
  EXAMPLES  
            
    $ glab issue view 123                                             
    $ glab issue show 123                                             
    $ glab issue view --web 123                                       
    $ glab issue view --comments 123                                  
    $ glab issue view https://gitlab.com/NAMESPACE/REPO/-/issues/123  
         
  FLAGS  
         
    -c --comments     Show issue comments and activities.
    -h --help         Show help for this command.
    -F --output       Format output as: text, json. (text)
    -p --page         Page number. (1)
    -P --per-page     Number of items to list per page. (20)
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --system-logs  Show system activities and logs.
    -w --web          Open issue in a browser. Uses the default browser, or the browser specified in the $BROWSER variable.
```


### glab-iteration/SKILL.md

---
name: glab-iteration
description: Manage GitLab iterations for project planning and sprint management. Use when creating iterations, assigning issues to sprints, or viewing iteration progress. Triggers on iteration, sprint, iteration planning, sprint planning.
---

# glab iteration

## Overview

```

  Retrieve iteration information.                                                                                       
         
  USAGE  
         
    glab iteration <command> [command] [--flags]  
            
  COMMANDS  
            
    list [--flags]  List project iterations
         
  FLAGS  
         
    -h --help       Show help for this command.
    -R --repo       Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab iteration --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-iteration/references/commands.md

# glab iteration help

> Help output captured from `glab iteration --help`.

```

  Retrieve iteration information.                                                                                       
         
  USAGE  
         
    glab iteration <command> [command] [--flags]  
            
  COMMANDS  
            
    list [--flags]  List project iterations
         
  FLAGS  
         
    -h --help       Show help for this command.
    -R --repo       Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## iteration list

```

  List project iterations                                                                                               
         
  USAGE  
         
    glab iteration list [--flags]              
            
  EXAMPLES  
            
    - glab iteration list                      
    - glab iteration ls                        
    - glab iteration list -R owner/repository  
    - glab iteration list -g mygroup           
         
  FLAGS  
         
    -g --group     List iterations for a group.
    -h --help      Show help for this command.
    -F --output    Format output as: text, json. (text)
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```


### glab-job/SKILL.md

---
name: glab-job
description: Work with individual CI/CD jobs including view, retry, cancel, trace logs, and download artifacts. Use when debugging job failures, viewing job logs, retrying jobs, or managing job execution. Triggers on job, CI job, job logs, retry job, job artifacts.
---

# glab job

Work with individual CI/CD jobs.

## Quick start

```bash
# View job details
glab job view <job-id>

# Download job artifacts
glab job artifact main build-job

# Retry a failed job
glab ci retry <job-id>

# View job logs
glab ci trace <job-id>
```

## Decision: Pipeline vs Job Commands?

```
What level are you working at?
├─ Entire pipeline (all jobs)
│  └─ Use glab-ci commands:
│     ├─ glab ci status     (pipeline status)
│     ├─ glab ci view       (all jobs in pipeline)
│     ├─ glab ci run        (trigger new pipeline)
│     └─ glab ci cancel     (cancel entire pipeline)
│
└─ Individual job
   └─ Use glab-job or glab ci job commands:
      ├─ glab ci trace <job-id>    (job logs)
      ├─ glab ci retry <job-id>    (retry one job)
      ├─ glab job view <job-id>    (job details)
      └─ glab job artifact <ref> <job> (job artifacts)
```

**Use `glab ci` (pipeline-level) when:**
- Checking overall build status
- Viewing all jobs in a pipeline
- Triggering new pipeline runs
- Validating `.gitlab-ci.yml`

**Use `glab job` (job-level) when:**
- Debugging a specific failed job
- Downloading artifacts from a specific job
- Retrying individual jobs (not entire pipeline)
- Viewing detailed job information

## Common workflows

### Debugging a failed job

1. **Find the failed job:**
   ```bash
   glab ci view  # Shows all jobs, highlights failures
   ```

2. **View job logs:**
   ```bash
   glab ci trace <job-id>
   ```

3. **Retry the job:**
   ```bash
   glab ci retry <job-id>
   ```

### Working with artifacts

**Download artifacts from specific job:**
```bash
glab job artifact main build-job
```

**Download artifacts from latest successful run:**
```bash
glab job artifact main build-job --artifact-type job
```

### Job monitoring

**Watch job logs in real-time:**
```bash
glab ci trace <job-id>  # Follows logs until completion
```

**Check specific job status:**
```bash
glab job view <job-id>
```

## Related Skills

**Pipeline operations:**
- See `glab-ci` for pipeline-level commands
- Use `glab ci view` to see all jobs in a pipeline
- Script: `scripts/ci-debug.sh` for automated failure diagnosis

**CI/CD configuration:**
- See `glab-variable` for managing job variables
- See `glab-schedule` for scheduled job runs

## Command reference

For complete command documentation and all flags, see [references/commands.md](references/commands.md).

**Available commands:**
- `artifact` - Download job artifacts
- `view` - View job details
- Most job operations use `glab ci <command> <job-id>`:
  - `glab ci trace <job-id>` - View logs
  - `glab ci retry <job-id>` - Retry job
  - `glab ci cancel <job-id>` - Cancel job

### glab-job/references/commands.md

# glab job help

> Help output captured from `glab job --help`.

```

  Work with GitLab CI/CD jobs.                                                                                          
         
  USAGE  
         
    glab job <command> [command] [--flags]  
            
  COMMANDS  
            
    artifact <refName> <jobName> [--flags]  Download all artifacts from the last pipeline.
         
  FLAGS  
         
    -h --help                               Show help for this command.
    -R --repo                               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## job artifact

```

  Download all artifacts from the last pipeline.                                                                        
         
  USAGE  
         
    glab job artifact <refName> <jobName> [--flags]      
            
  EXAMPLES  
            
    $ glab job artifact main build                       
    $ glab job artifact main deploy --path="artifacts/"  
    $ glab job artifact main deploy --list-paths         
         
  FLAGS  
         
    -h --help        Show help for this command.
    -l --list-paths  Print the paths of downloaded artifacts.
    -p --path        Path to download the artifact files. (./)
    -R --repo        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```


### glab-label/SKILL.md

---
name: glab-label
description: Manage GitLab labels including create, list, update, and delete operations at project and group level. Use when organizing issues/MRs with labels, creating label taxonomies, or managing label colors/descriptions. Triggers on label, tag, issue label, create label, manage labels.
---

# glab label

Manage labels at project and group level.

## Quick start

```bash
# Create project label
glab label create --name bug --color "#FF0000"

# Create group label
glab label create --group my-group --name priority::high --color "#FF6B00"

# List labels
glab label list

# Update label
glab label edit bug --color "#CC0000" --description "Software defects"

# Delete label
glab label delete bug
```

## Decision: Project vs Group Labels?

```
Where should this label live?
├─ Used across multiple projects in a group
│  └─ Group-level: glab label create --group <group> --name <label>
└─ Specific to one project
   └─ Project-level: glab label create --name <label>
```

**Use group-level labels when:**
- You want consistent labeling across all projects in a group
- Managing organization-wide workflows
- Examples: `priority::high`, `type::bug`, `status::blocked`
- Reduces duplication and ensures consistency

**Use project-level labels when:**
- Label is specific to project workflow
- Team wants control over their own labels
- Examples: `needs-ux-review`, `deploy-to-staging`, `legacy-code`

## Common workflows

### Creating a label taxonomy

**Set up priority labels (group-level):**
```bash
glab label create --group engineering --name "priority::critical" --color "#FF0000"
glab label create --group engineering --name "priority::high" --color "#FF6B00"
glab label create --group engineering --name "priority::medium" --color "#FFA500"
glab label create --group engineering --name "priority::low" --color "#FFFF00"
```

**Set up type labels (group-level):**
```bash
glab label create --group engineering --name "type::bug" --color "#FF0000"
glab label create --group engineering --name "type::feature" --color "#00FF00"
glab label create --group engineering --name "type::maintenance" --color "#0000FF"
```

### Managing project-specific labels

**Create workflow labels:**
```bash
glab label create --name "needs-review" --color "#428BCA"
glab label create --name "ready-to-merge" --color "#5CB85C"
glab label create --name "blocked" --color "#D9534F"
```

### Bulk operations

**List all labels to review:**
```bash
glab label list --per-page 100 > labels.txt
```

**Delete deprecated labels:**
```bash
glab label delete old-label-1
glab label delete old-label-2
```

## Related Skills

**Using labels:**
- See `glab-issue` for applying labels to issues
- See `glab-mr` for applying labels to merge requests
- Script: `scripts/batch-label-issues.sh` for bulk labeling

## Command reference

For complete command documentation and all flags, see [references/commands.md](references/commands.md).

**Available commands:**
- `create` - Create label (project or group)
- `list` - List labels
- `edit` - Update label properties
- `delete` - Delete label
- `get` - View single label details

### glab-label/references/commands.md

# glab label help

> Help output captured from `glab label --help`.

```

  Manage labels on remote.                                                                                              
         
  USAGE  
         
    glab label <command> [command] [--flags]  
            
  COMMANDS  
            
    create [--flags]  Create labels for a repository or project.
    delete [--flags]  Delete labels for a repository or project.
    edit [--flags]    Edit group or project label.
    get <label-id>    Returns a single label specified by the ID.
    list [--flags]    List labels in the repository.
         
  FLAGS  
         
    -h --help         Show help for this command.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## label create

```

  Create labels for a repository or project.                                                                            
         
  USAGE  
         
    glab label create [--flags]        
            
  EXAMPLES  
            
    $ glab label create                
    $ glab label new                   
    $ glab label create -R owner/repo  
         
  FLAGS  
         
    -c --color        Color of the label, in plain or HEX code. (#428BCA)
    -d --description  Label description.
    -h --help         Show help for this command.
    -n --name         Name of the label.
    -p --priority     Label priority.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## label delete

```

  Delete labels for a repository or project.                                                                            
         
  USAGE  
         
    glab label delete [--flags]            
            
  EXAMPLES  
            
    $ glab label delete foo                
    $ glab label delete -R owner/repo foo  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## label edit

```

  Edit group or project label.                                                                                          
         
  USAGE  
         
    glab label edit [--flags]        
            
  EXAMPLES  
            
    $ glab label edit                
    $ glab label edit -R owner/repo  
         
  FLAGS  
         
    -c --color        The color of the label given in 6-digit hex notation with leading ‘#’ sign.
    -d --description  Label description.
    -h --help         Show help for this command.
    -l --label-id     The label ID we are updating.
    -n --new-name     The new name of the label.
    -p --priority     Label priority.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## label get

```

  Returns a single label specified by the ID.                                                                           
         
  USAGE  
         
    glab label get <label-id> [--flags]            
            
  EXAMPLES  
            
    # Get label info using label 1234 as argument  
    $ glab label get 1234                          
                                                   
    # Get info about a label in another project    
    $ glab label get 1234 -R owner/repo            
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## label list

```

  List labels in the repository.                                                                                        
         
  USAGE  
         
    glab label list [--flags]              
            
  EXAMPLES  
            
    $ glab label list                      
    $ glab label ls                        
    $ glab label list -R owner/repository  
    $ glab label list -g mygroup           
         
  FLAGS  
         
    -g --group     List labels for a group.
    -h --help      Show help for this command.
    -F --output    Format output as: text, json. (text)
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```


### glab-mcp/SKILL.md

---
name: glab-mcp
description: Work with Model Context Protocol (MCP) server for AI assistant integration. Exposes GitLab features as tools for AI assistants (like Claude Code) to interact with projects, issues, merge requests, and pipelines. Use when integrating AI assistants with GitLab or working with MCP servers. Triggers on MCP, Model Context Protocol, AI assistant integration, glab mcp serve.
---

# glab mcp

## Overview

```

  Manage Model Context Protocol server features for GitLab integration.                                                 
                                                                                                                        
  The MCP server exposes GitLab features as tools for use by                                                            
  AI assistants (like Claude Code) to interact with GitLab projects, issues,                                            
  merge requests, pipelines, and other resources.                                                                       
                                                                                                                        
  This feature is an experiment and is not ready for production use.                                                    
  It might be unstable or removed at any time.                                                                          
  For more information, see                                                                                             
  https://docs.gitlab.com/policy/development_stages_support/.                                                           
                                                                                                                        
         
  USAGE  
         
    glab mcp <command> [command] [--flags]  
            
  EXAMPLES  
            
    $ glab mcp serve                        
            
  COMMANDS  
            
    serve      Start a MCP server with stdio transport. (EXPERIMENTAL)
         
  FLAGS  
         
    -h --help  Show help for this command.
```

## Quick start

```bash
glab mcp --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-mcp/references/commands.md

# glab mcp help

> Help output captured from `glab mcp --help`.

```

  Manage Model Context Protocol server features for GitLab integration.                                                 
                                                                                                                        
  The MCP server exposes GitLab features as tools for use by                                                            
  AI assistants (like Claude Code) to interact with GitLab projects, issues,                                            
  merge requests, pipelines, and other resources.                                                                       
                                                                                                                        
  This feature is an experiment and is not ready for production use.                                                    
  It might be unstable or removed at any time.                                                                          
  For more information, see                                                                                             
  https://docs.gitlab.com/policy/development_stages_support/.                                                           
                                                                                                                        
         
  USAGE  
         
    glab mcp <command> [command] [--flags]  
            
  EXAMPLES  
            
    $ glab mcp serve                        
            
  COMMANDS  
            
    serve      Start a MCP server with stdio transport. (EXPERIMENTAL)
         
  FLAGS  
         
    -h --help  Show help for this command.
```

## mcp serve

```

  Start a Model Context Protocol server to expose GitLab features                                                       
  as tools for AI assistants like Claude Code.                                                                          
                                                                                                                        
  The server uses stdio (standard input and output) transport for                                                       
  communication, and provides tools to:                                                                                 
                                                                                                                        
  - Manage issues (list, create, update, close, add notes)                                                              
  - Manage merge requests (list, create, update, merge, add notes)                                                      
  - Manage projects (list, get details)                                                                                 
  - Manage CI/CD pipelines and jobs                                                                                     
                                                                                                                        
  To configure this server in Claude Code, add this code to your                                                        
  MCP settings:                                                                                                         
                                                                                                                        
  ```json                                                                                                               
  {                                                                                                                     
    "mcpServers": {                                                                                                     
      "glab": {                                                                                                         
        "type": "stdio",                                                                                                
        "command": "glab",                                                                                              
        "args": ["mcp", "serve"]                                                                                        
      }                                                                                                                 
    }                                                                                                                   
  }                                                                                                                     
  ```                                                                                                                   
                                                                                                                        
  This feature is an experiment and is not ready for production use.                                                    
  It might be unstable or removed at any time.                                                                          
  For more information, see                                                                                             
  https://docs.gitlab.com/policy/development_stages_support/.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab mcp serve [--flags]  
            
  EXAMPLES  
            
    $ glab mcp serve          
         
  FLAGS  
         
    -h --help  Show help for this command.
```


### glab-milestone/SKILL.md

---
name: glab-milestone
description: Manage project milestones including create, list, update, view, and close operations. Use when planning releases, tracking milestone progress, or organizing issues/MRs by milestone. Triggers on milestone, release planning, milestone progress, version milestone.
---

# glab milestone

## Overview

```

  Manage group or project milestones.                                                                                   
         
  USAGE  
         
    glab milestone <command> [command] [--flags]  
            
  COMMANDS  
            
    create [--flags]  Create a group or project milestone.
    delete [--flags]  Delete a group or project milestone.
    edit [--flags]    Edit a group or project milestone.
    get [--flags]     Get a milestones via an ID for a project or group.
    list [--flags]    Get a list of milestones for a project or group.
         
  FLAGS  
         
    -h --help         Show help for this command.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab milestone --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-milestone/references/commands.md

# glab milestone help

> Help output captured from `glab milestone --help`.

```

  Manage group or project milestones.                                                                                   
         
  USAGE  
         
    glab milestone <command> [command] [--flags]  
            
  COMMANDS  
            
    create [--flags]  Create a group or project milestone.
    delete [--flags]  Delete a group or project milestone.
    edit [--flags]    Edit a group or project milestone.
    get [--flags]     Get a milestones via an ID for a project or group.
    list [--flags]    Get a list of milestones for a project or group.
         
  FLAGS  
         
    -h --help         Show help for this command.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## milestone create

```

  Create a group or project milestone.                                                                                  
         
  USAGE  
         
    glab milestone create [--flags]                                                                  
            
  EXAMPLES  
            
    # Create milestone for the current project                                                       
    $ glab milestone create --title='Example title' --due-date='2025-12-16'                          
                                                                                                     
    # Create milestone for the specified project                                                     
    $ glab milestone create --title='Example group milestone' --due-date='2025-12-16' --project 123  
                                                                                                     
    # Create milestone for the specified group                                                       
    $ glab milestone create --title='Example group milestone' --due-date='2025-12-16' --group 456    
         
  FLAGS  
         
    --description  Description of the milestone.
    --due-date     Due date for the milestone. Expected in ISO 8601 format (2025-04-15T08:00:00Z).
    --group        The ID or URL-encoded path of the group.
    -h --help      Show help for this command.
    --project      The ID or URL-encoded path of the project.
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --start-date   Start date for the milestone. Expected in ISO 8601 format (2025-04-15T08:00:00Z).
    --title        Title of the milestone.
```

## milestone delete

```

  Delete a group or project milestone.                                                                                  
         
  USAGE  
         
    glab milestone delete [--flags]                     
            
  EXAMPLES  
            
    # Delete milestone for the current project          
    $ glab milestone delete 123                         
                                                        
    # Delete milestone for the specified project        
    $ glab milestone delete 123 --project project-name  
                                                        
    # Delete milestone for the specified group          
    $ glab milestone delete 123 --group group-name      
         
  FLAGS  
         
    --group    The ID or URL-encoded path of the group.
    -h --help  Show help for this command.
    --project  The ID or URL-encoded path of the project.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## milestone edit

```

  Edit a group or project milestone.                                                                                    
         
  USAGE  
         
    glab milestone edit [--flags]                                                                                     
            
  EXAMPLES  
            
    # Edit milestone for the current project                                                                          
    $ glab milestone edit 123 --title='Example title' --due-date='2025-12-16'                                         
                                                                                                                      
    # Edit milestone for the specified project                                                                        
    $ glab milestone edit 123 --title='Example group milestone' --due-date='2025-12-16' --project example-path/proj…  
                                                                                                                      
    # Edit milestone for the specified group                                                                          
    $ glab milestone edit 123 --title='Example group milestone' --due-date='2025-12-16' --group 789                   
         
  FLAGS  
         
    --description  Description of the milestone.
    --due-date     Due date for the milestone. Expected in ISO 8601 format (2025-04-15T08:00:00Z).
    --group        The ID or URL-encoded path of the group.
    -h --help      Show help for this command.
    --project      The ID or URL-encoded path of the project.
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --start-date   Start date for the milestone. Expected in ISO 8601 format (2025-04-15T08:00:00Z).
    --state        State of the milestone. Can be 'activate' or 'close'.
    --title        Title of the milestone.
```

## milestone get

```

  Get a milestones via an ID for a project or group.                                                                    
         
  USAGE  
         
    glab milestone get [--flags]                     
            
  EXAMPLES  
            
    # Get milestone for the current project          
    $ glab milestone get 123                         
                                                     
    # Get milestone for the specified project        
    $ glab milestone get 123 --project project-name  
                                                     
    # Get milestone for the specified group          
    $ glab milestone get 123 --group group-name      
         
  FLAGS  
         
    --group    The ID or URL-encoded path of the group.
    -h --help  Show help for this command.
    --project  The ID or URL-encoded path of the project.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## milestone list

```

  Get a list of milestones for a project or group.                                                                      
         
  USAGE  
         
    glab milestone list [--flags]                               
            
  EXAMPLES  
            
    # List milestones for a given project                       
    $ glab milestone list --project 123                         
    $ glab milestone list --project example-group/project-path  
                                                                
    # List milestones for a group                               
    $ glab milestone list --group example-group                 
                                                                
    # List only active milestones for a given group             
    $ glab milestone list --group example-group --state active  
         
  FLAGS  
         
    --group              The ID or URL-encoded path of the group.
    -h --help            Show help for this command.
    --include-ancestors  Include milestones from all parent groups.
    -p --page            Page number. (1)
    -P --per-page        Number of items to list per page. (20)
    --project            The ID or URL-encoded path of the project.
    -R --repo            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --search             Return only milestones with a title or description matching the provided string.
    --show-id            Show IDs in table output.
    --state              Return only 'active' or 'closed' milestones.
    --title              Return only the milestones having the given title.
```


### glab-mr/SKILL.md

---
name: glab-mr
description: Create, view, manage, approve, and merge GitLab merge requests. Use when working with MRs: creating from branches/issues, reviewing, approving, adding comments, checking out locally, viewing diffs, rebasing, merging, or managing state. Triggers on merge request, MR, pull request, PR, review, approve, merge.
---

# glab mr

Create, view, and manage GitLab merge requests.

## Quick start

```bash
# Create MR from current branch
glab mr create --fill

# List my MRs
glab mr list --assignee=@me

# Review an MR
glab mr checkout 123
glab mr diff
glab mr approve

# Merge an MR
glab mr merge 123 --when-pipeline-succeeds --remove-source-branch
```

## Common workflows

### Creating MRs

**From current branch:**
```bash
glab mr create --fill --label bugfix --assignee @reviewer
```

**From issue:**
```bash
glab mr for 456  # Creates MR linked to issue #456
```

**Draft MR:**
```bash
glab mr create --draft --title "WIP: Feature X"
```

### Review workflow

1. **List pending reviews:**
   ```bash
   glab mr list --reviewer=@me --state=opened
   ```

2. **Checkout and test:**
   ```bash
   glab mr checkout 123
   npm test
   ```

3. **Leave feedback:**
   ```bash
   glab mr note 123 -m "Looks good, one question about the cache logic"
   ```

4. **Approve:**
   ```bash
   glab mr approve 123
   ```

**Automated review workflow:**

For repetitive review tasks, use the automation script:
```bash
scripts/mr-review-workflow.sh 123
scripts/mr-review-workflow.sh 123 "pnpm test"
```

This automatically: checks out → runs tests → posts result → approves if passed.

### Merge strategies

**Auto-merge when pipeline passes:**
```bash
glab mr merge 123 --when-pipeline-succeeds --remove-source-branch
```

**Squash commits:**
```bash
glab mr merge 123 --squash
```

**Rebase before merge:**
```bash
glab mr rebase 123
glab mr merge 123
```

## Troubleshooting

**Merge conflicts:**
- Checkout MR: `glab mr checkout 123`
- Resolve conflicts manually in your editor
- Commit resolution: `git add . && git commit`
- Push: `git push`

**Cannot approve MR:**
- Check if you're the author (can't self-approve in most configs)
- Verify permissions: `glab mr approvers 123`
- Ensure MR is not in draft state

**Pipeline required but not running:**
- Check `.gitlab-ci.yml` exists in branch
- Verify CI/CD is enabled for project
- Trigger manually: `glab ci run`

**"MR already exists" error:**
- List existing MRs from branch: `glab mr list --source-branch <branch>`
- Close old MR if obsolete: `glab mr close <id>`
- Or update existing: `glab mr update <id> --title "New title"`

## Related Skills

**Working with issues:**
- See `glab-issue` for creating/managing issues
- Use `glab mr for <issue-id>` to create MR linked to issue
- Script: `scripts/create-mr-from-issue.sh` automates branch + MR creation

**CI/CD integration:**
- See `glab-ci` for pipeline status before merging
- Use `glab mr merge --when-pipeline-succeeds` for auto-merge

**Automation:**
- Script: `scripts/mr-review-workflow.sh` for automated review + test workflow

## Command reference

For complete command documentation and all flags, see [references/commands.md](references/commands.md).

**Available commands:**
- `approve` - Approve merge requests
- `checkout` - Check out an MR locally
- `close` - Close merge request
- `create` - Create new MR
- `delete` - Delete merge request
- `diff` - View changes in MR
- `for` - Create MR for an issue
- `list` - List merge requests
- `merge` - Merge/accept MR
- `note` - Add comment to MR
- `rebase` - Rebase source branch
- `reopen` - Reopen merge request
- `revoke` - Revoke approval
- `subscribe` / `unsubscribe` - Manage notifications
- `todo` - Add to-do item
- `update` - Update MR metadata
- `view` - Display MR details

### glab-mr/references/commands.md

# glab mr help

> Help output captured from `glab mr --help`.

## Table of Contents

**Most Used Commands:**
- [mr approve](#mr-approve) - Approve merge requests
- [mr checkout](#mr-checkout) - Check out an MR locally
- [mr create](#mr-create) - Create new MR
- [mr diff](#mr-diff) - View changes in MR
- [mr list](#mr-list) - List merge requests
- [mr merge](#mr-merge) - Merge/accept MR
- [mr note](#mr-note) - Add comment to MR
- [mr view](#mr-view) - Display MR details

**All Commands:**
- [mr approve](#mr-approve) | [mr approvers](#mr-approvers) | [mr checkout](#mr-checkout) | [mr close](#mr-close)
- [mr create](#mr-create) | [mr delete](#mr-delete) | [mr diff](#mr-diff) | [mr for](#mr-for)
- [mr issues](#mr-issues) | [mr list](#mr-list) | [mr merge](#mr-merge) | [mr note](#mr-note)
- [mr rebase](#mr-rebase) | [mr reopen](#mr-reopen) | [mr revoke](#mr-revoke) | [mr subscribe](#mr-subscribe)
- [mr todo](#mr-todo) | [mr unsubscribe](#mr-unsubscribe) | [mr update](#mr-update) | [mr view](#mr-view)

---

## Overview

```

  Create, view, and manage merge requests.                                                                              
         
  USAGE  
         
    glab mr <command> [command] [--flags]                                 
            
  EXAMPLES  
            
    $ glab mr create --fill --label bugfix                                
    $ glab mr merge 123                                                   
    $ glab mr note -m "needs to do X before it can be merged" branch-foo  
            
  COMMANDS  
            
    approve {<id> | <branch>} [--flags]           Approve merge requests.
    approvers [<id> | <branch>] [--flags]         List eligible approvers for merge requests in any state.
    checkout [<id> | <branch> | <url>] [--flags]  Check out an open merge request.
    close [<id> | <branch>]                       Close a merge request.
    create [--flags]                              Create a new merge request.
    delete [<id> | <branch>]                      Delete a merge request.
    diff [<id> | <branch>] [--flags]              View changes in a merge request.
    for [--flags]                                 Create a new merge request for an issue.
    issues [<id> | <branch>]                      Get issues related to a particular merge request.
    list [--flags]                                List merge requests.
    merge {<id> | <branch>} [--flags]             Merge or accept a merge request.
    note [<id> | <branch>] [--flags]              Add a comment or note to a merge request.
    rebase [<id> | <branch>] [--flags]            Rebase the source branch of a merge request against its target branch.
    reopen [<id>... | <branch>...]                Reopen a merge request.
    revoke [<id> | <branch>]                      Revoke approval on a merge request.
    subscribe [<id> | <branch>]                   Subscribe to a merge request.
    todo [<id> | <branch>]                        Add a to-do item to merge request.
    unsubscribe [<id> | <branch>]                 Unsubscribe from a merge request.
    update [<id> | <branch>] [--flags]            Update a merge request.
    view {<id> | <branch>} [--flags]              Display the title, body, and other information about a merge request.
         
  FLAGS  
         
    -h --help                                     Show help for this command.
    -R --repo                                     Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr approve

```

  Approve merge requests.                                                                                               
         
  USAGE  
         
    glab mr approve {<id> | <branch>} [--flags]                     
            
  EXAMPLES  
            
    $ glab mr approve 235                                           
    $ glab mr approve 123 345                                       
    $ glab mr approve branch-1                                      
    $ glab mr approve branch-2 branch-3                             
                                                                    
    # Finds open merge request from current branch and approves it  
    $ glab mr approve                                               
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --sha   Sha, which must match the SHA of the HEAD commit of the merge request.
```

## mr approvers

```

  List eligible approvers for merge requests in any state.                                                              
         
  USAGE  
         
    glab mr approvers [<id> | <branch>] [--flags]  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr checkout

```

  Check out an open merge request.                                                                                      
         
  USAGE  
         
    glab mr checkout [<id> | <branch> | <url>] [--flags]                        
            
  EXAMPLES  
            
    $ glab mr checkout 1                                                        
    $ glab mr checkout branch                                                   
    $ glab mr checkout 12 --branch todo-fix                                     
    $ glab mr checkout new-feature --set-upstream-to=upstream/main              
    $ glab mr checkout https://gitlab.com/gitlab-org/cli/-/merge_requests/1234  
                                                                                
    # Uses the checked-out branch                                               
    $ glab mr checkout                                                          
         
  FLAGS  
         
    -b --branch           Check out merge request with name <branch>.
    -h --help             Show help for this command.
    -R --repo             Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -u --set-upstream-to  Set tracking of checked-out branch to [REMOTE/]BRANCH.
```

## mr close

```

  Close a merge request.                                                                                                
         
  USAGE  
         
    glab mr close [<id> | <branch>] [--flags]  
            
  EXAMPLES  
            
    $ glab mr close 1                          
                                               
    # Close multiple merge requests at once    
    $ glab mr close 1 2 3 4                    
                                               
    # Use the checked-out branch               
    $ glab mr close                            
                                               
    $ glab mr close branch                     
    $ glab mr close username:branch            
    $ glab mr close branch -R another/repo     
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr create

```

  Create a new merge request.                                                                                           
         
  USAGE  
         
    glab mr create [--flags]                            
            
  EXAMPLES  
            
    $ glab mr new                                       
    $ glab mr create -a username -t "fix annoying bug"  
    $ glab mr create -f --draft --label RFC             
    $ glab mr create --fill --web                       
    $ glab mr create --fill --fill-commit-body --yes    
         
  FLAGS  
         
    --allow-collaboration   Allow commits from other members.
    -a --assignee           Assign merge request to people by their `usernames`. Multiple usernames can be comma-separated or specified by repeating the flag.
    --copy-issue-labels     Copy labels from issue to the merge request. Used with --related-issue.
    --create-source-branch  Create a source branch if it does not exist.
    -d --description        Supply a description for the merge request. Set to "-" to open an editor.
    --draft                 Mark merge request as a draft.
    -f --fill               Do not prompt for title or description, and just use commit info. Sets `push` to `true`, and pushes the branch.
    --fill-commit-body      Fill description with each commit body when multiple commits. Can only be used with --fill.
    -H --head               Select another head repository using the `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format, the project ID, or the full URL.
    -h --help               Show help for this command.
    -l --label              Add label by name. Multiple labels can be comma-separated or specified by repeating the flag.
    -m --milestone          The global ID or title of a milestone to assign.
    --no-editor             Don't open editor to enter a description. If true, uses prompt. Defaults to false.
    --push                  Push committed changes after creating merge request. Make sure you have committed changes.
    --recover               Save the options to a file if the merge request creation fails. If the file exists, the options are loaded from the recovery file. (EXPERIMENTAL)
    -i --related-issue      Create a merge request for an issue. If --title is not provided, uses the issue title.
    --remove-source-branch  Remove source branch on merge.
    -R --repo               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --reviewer              Request review from users by their `usernames`. Multiple usernames can be comma-separated or specified by repeating the flag.
    --signoff               Append a DCO signoff to the merge request description.
    -s --source-branch      Create a merge request from this branch. Default is the current branch.
    --squash-before-merge   Squash commits into a single commit when merging.
    -b --target-branch      The target or base branch into which you want your code merged into.
    -t --title              Supply a title for the merge request.
    -w --web                Continue merge request creation in a browser.
    --wip                   Mark merge request as a draft. Alternative to --draft.
    -y --yes                Skip submission confirmation prompt. Use --fill to skip all optional prompts.
```

## mr delete

```

  Delete a merge request.                                                                                               
         
  USAGE  
         
    glab mr delete [<id> | <branch>] [--flags]              
            
  EXAMPLES  
            
    $ glab mr delete 123                                    
                                                            
    # Delete multiple merge requests by ID and branch name  
    $ glab mr delete 123 branch-name 789                    
                                                            
    # Delete merge requests !1, !2, !3, !4, !5              
    $ glab mr delete 1,2,branch-related-to-mr-3,4,5         
                                                            
    $ glab mr del 123                                       
    $ glab mr delete branch                                 
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr diff

```

  View changes in a merge request.                                                                                      
         
  USAGE  
         
    glab mr diff [<id> | <branch>] [--flags]  
            
  EXAMPLES  
            
    $ glab mr diff 123                        
    $ glab mr diff branch                     
                                              
    # Get merge request from current branch   
    $ glab mr diff                            
                                              
    $ glab mr diff 123 --color=never          
         
  FLAGS  
         
    --color    Use color in diff output: always, never, auto. (auto)
    -h --help  Show help for this command.
    --raw      Use raw diff format that can be piped to commands
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr for

```
Command "for" is deprecated, use `glab mr create --related-issue <issueID>`

  Create a new merge request for an issue.                                                                              
         
  USAGE  
         
    glab mr for [--flags]                                             
            
  EXAMPLES  
            
    # Create merge request for issue 34                               
    $ glab mr for 34                                                  
                                                                      
    # Create merge request for issue 34 and mark as work in progress  
    $ glab mr for 34 --wip                                            
                                                                      
    $ glab mr new-for 34                                              
    $ glab mr create-for 34                                           
         
  FLAGS  
         
    --allow-collaboration   Allow commits from other members.
    -a --assignee           Assign merge request to people by their IDs. Multiple values should be comma-separated.
    --draft                 Mark merge request as a draft. (true)
    -h --help               Show help for this command.
    -l --label              Add label by name. Multiple labels should be comma-separated.
    -m --milestone          Add milestone by <id> for this merge request. (-1)
    --remove-source-branch  Remove source branch on merge.
    -R --repo               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -b --target-branch      The target or base branch into which you want your code merged.
    --wip                   Mark merge request as a work in progress. Overrides --draft.
    --with-labels           Copy labels from issue to the merge request.
```

## mr issues

```

  Get issues related to a particular merge request.                                                                     
         
  USAGE  
         
    glab mr issues [<id> | <branch>] [--flags]  
            
  EXAMPLES  
            
    # List issues for merge request 46          
    $ glab mr issues 46                         
    $ glab mr issues branch                     
                                                
    # Use the checked-out branch                
    $ glab mr issues                            
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr list

```

  List merge requests.                                                                                                  
         
  USAGE  
         
    glab mr list [--flags]                                              
            
  EXAMPLES  
            
    $ glab mr list --all                                                
    $ glab mr ls -a                                                     
    $ glab mr list --assignee=@me                                       
    $ glab mr list --reviewer=@me                                       
    $ glab mr list --source-branch=new-feature                          
    $ glab mr list --target-branch=main                                 
    $ glab mr list --search "this adds feature X"                       
    $ glab mr list --label needs-review                                 
    $ glab mr list --not-label waiting-maintainer-feedback,subsystem-x  
    $ glab mr list -M --per-page 10                                     
    $ glab mr list --draft                                              
    $ glab mr list --not-draft                                          
         
  FLAGS  
         
    -A --all            Get all merge requests.
    -a --assignee       Get only merge requests assigned to users. Multiple users can be comma-separated or specified by repeating the flag.
    --author            Filter merge request by author <username>.
    -c --closed         Get only closed merge requests.
    --created-after     Filter merge requests created after a certain date (ISO 8601 format).
    --created-before    Filter merge requests created after a certain date (ISO 8601 format).
    -d --draft          Filter by draft merge requests.
    -g --group          Select a group/subgroup. This option is ignored if a repo argument is set.
    -h --help           Show help for this command.
    -l --label          Filter merge request by label <name>. Multiple labels can be comma-separated or specified by repeating the flag.
    -M --merged         Get only merged merge requests.
    -m --milestone      Filter merge request by milestone <id>.
    --not-draft         Filter by non-draft merge requests.
    --not-label         Filter merge requests by not having label <name>. Multiple labels can be comma-separated or specified by repeating the flag.
    -o --order          Order merge requests by <field>. Order options: created_at, updated_at, merged_at, title, priority, label_priority, milestone_due, and popularity.
    -F --output         Format output as: text, json. (text)
    -p --page           Page number. (1)
    -P --per-page       Number of items to list per page. (30)
    -R --repo           Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -r --reviewer       Get only merge requests with users as reviewer. Multiple users can be comma-separated or specified by repeating the flag.
    --search            Filter by <string> in title and description.
    -S --sort           Sort direction for --order field: asc or desc.
    -s --source-branch  Filter by source branch <name>.
    -t --target-branch  Filter by target branch <name>.
```

## mr merge

```

  Merge or accept a merge request.                                                                                      
         
  USAGE  
         
    glab mr merge {<id> | <branch>} [--flags]       
            
  EXAMPLES  
            
    # Merge a merge request                         
    $ glab mr merge 235                             
    $ glab mr accept 235                            
                                                    
    # Finds open merge request from current branch  
    $ glab mr merge                                 
         
  FLAGS  
         
    --auto-merge               Set auto-merge. (true)
    -h --help                  Show help for this command.
    -m --message               Custom merge commit message.
    -r --rebase                Rebase the commits onto the base branch.
    -d --remove-source-branch  Remove source branch on merge.
    -R --repo                  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --sha                      Merge only if the HEAD of the source branch matches this SHA. Use to ensure that only reviewed commits are merged.
    -s --squash                Squash commits on merge.
    --squash-message           Custom squash commit message.
    -y --yes                   Skip submission confirmation prompt.
```

## mr note

```

  Add a comment or note to a merge request.                                                                             
         
  USAGE  
         
    glab mr note [<id> | <branch>] [--flags]                     
            
  EXAMPLES  
            
    # Add a comment to merge request with ID 123                 
    $ glab mr note 123 -m "Looks good to me!"                    
                                                                 
    # Add a comment to the merge request for the current branch  
    $ glab mr note -m "LGTM"                                     
                                                                 
    # Open your editor to compose a multi-line comment           
    $ glab mr note 123                                           
         
  FLAGS  
         
    -h --help     Show help for this command.
    -m --message  Comment or note message.
    -R --repo     Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --unique      Don't create a comment or note if it already exists.
```

## mr rebase

```

  If you don't have permission to push to the merge request's source branch, you'll get a 403 Forbidden response.       
                                                                                                                        
         
  USAGE  
         
    glab mr rebase [<id> | <branch>] [--flags]  
            
  EXAMPLES  
            
    # Rebase merge request 123                  
    $ glab mr rebase 123                        
                                                
    # Rebase current branch                     
    $ glab mr rebase                            
                                                
    # Rebase merge request from branch          
    $ glab mr rebase branch                     
    $ glab mr rebase branch --skip-ci           
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --skip-ci  Rebase merge request while skipping CI/CD pipeline.
```

## mr reopen

```

  Reopen a merge request.                                                                                               
         
  USAGE  
         
    glab mr reopen [<id>... | <branch>...] [--flags]             
            
  EXAMPLES  
            
    # Reopen merge request 123                                   
    $ glab mr reopen 123                                         
                                                                 
    # Reopen merge requests 123, 456, and 789                    
    $ glab mr reopen 123 456 789                                 
                                                                 
    # Reopen merge requests from branches branch-1 and branch-2  
    $ glab mr reopen branch-1 branch-2                           
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr revoke

```

  Revoke approval on a merge request.                                                                                   
         
  USAGE  
         
    glab mr revoke [<id> | <branch>] [--flags]             
            
  EXAMPLES  
            
    # Revoke approval on a merge request                   
    $ glab mr revoke 123                                   
    $ glab mr unapprove 123                                
    $ glab mr revoke branch                                
                                                           
    # Revoke approval on the currently checked out branch  
    $ glab mr revoke                                       
    # Revoke approval on merge request 123 on branch 456   
    $ glab mr revoke 123 branch 456                        
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr subscribe

```

  Subscribe to a merge request.                                                                                         
         
  USAGE  
         
    glab mr subscribe [<id> | <branch>] [--flags]  
            
  EXAMPLES  
            
    # Subscribe to a merge request                 
    $ glab mr subscribe 123                        
    $ glab mr sub 123                              
    $ glab mr subscribe branch                     
                                                   
    # Subscribe to multiple merge requests         
    $ glab mr subscribe 123 branch                 
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr todo

```

  Add a to-do item to merge request.                                                                                    
         
  USAGE  
         
    glab mr todo [<id> | <branch>] [--flags]  
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr unsubscribe

```

  Unsubscribe from a merge request.                                                                                     
         
  USAGE  
         
    glab mr unsubscribe [<id> | <branch>] [--flags]  
            
  EXAMPLES  
            
    # Unsubscribe from a merge request               
    $ glab mr unsubscribe 123                        
    $ glab mr unsub 123                              
    $ glab mr unsubscribe branch                     
                                                     
    # Unsubscribe from multiple merge requests       
    $ glab mr unsubscribe 123 branch                 
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## mr update

```

  Update a merge request.                                                                                               
         
  USAGE  
         
    glab mr update [<id> | <branch>] [--flags]           
            
  EXAMPLES  
            
    # Mark a merge request as ready                      
    $ glab mr update 23 --ready                          
                                                         
    # Mark a merge request as draft                      
    $ glab mr update 23 --draft                          
                                                         
    # Updates the merge request for the current branch   
    $ glab mr update --draft                             
                                                         
    # Update merge request with commit information       
    $ glab mr update 23 --fill --fill-commit-body --yes  
         
  FLAGS  
         
    -a --assignee           Assign users via username. Prefix with '!' or '-' to remove from existing assignees, '+' to add. Otherwise, replace existing assignees with given users. Multiple usernames can be comma-separated or specified by repeating the flag.
    -d --description        Merge request description. Set to "-" to open an editor.
    --draft                 Mark merge request as a draft.
    -f --fill               Do not prompt for title or body, and just use commit info.
    --fill-commit-body      Fill body with each commit body when multiple commits. Can only be used with --fill.
    -h --help               Show help for this command.
    -l --label              Add labels.
    --lock-discussion       Lock discussion on merge request.
    -m --milestone          Title of the milestone to assign. Set to "" or 0 to unassign.
    -r --ready              Mark merge request as ready to be reviewed and merged.
    --remove-source-branch  Toggles the removal of the source branch on merge.
    -R --repo               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --reviewer              Request review from users by their usernames. Prefix with '!' or '-' to remove from existing reviewers, '+' to add. Otherwise, replace existing reviewers with given users. Multiple usernames can be comma-separated or specified by repeating the flag.
    --squash-before-merge   Toggles the option to squash commits into a single commit when merging.
    --target-branch         Set target branch.
    -t --title              Title of merge request.
    --unassign              Unassign all users.
    -u --unlabel            Remove labels.
    --unlock-discussion     Unlock discussion on merge request.
    --wip                   Mark merge request as a work in progress. Alternative to --draft.
    -y --yes                Skip confirmation prompt.
```

## mr view

```

  Display the title, body, and other information about a merge request.                                                 
         
  USAGE  
         
    glab mr view {<id> | <branch>} [--flags]  
         
  FLAGS  
         
    -c --comments     Show merge request comments and activities.
    -h --help         Show help for this command.
    -F --output       Format output as: text, json. (text)
    -p --page         Page number.
    -P --per-page     Number of items to list per page. (20)
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --system-logs  Show system activities and logs.
    -w --web          Open merge request in a browser. Uses default browser or browser specified in BROWSER variable.
```


### glab-opentofu/SKILL.md

---
name: glab-opentofu
description: Work with OpenTofu state management in GitLab. Use when managing Terraform/OpenTofu state, configuring state backends, or working with infrastructure as code. Triggers on OpenTofu, Terraform, state management, infrastructure as code, IaC.
---

# glab opentofu

## Overview

```

  Work with the OpenTofu or Terraform integration.                                                                      
         
  USAGE  
         
    glab opentofu <command> [command] [--flags]  
            
  COMMANDS  
            
    init <state> [--flags]               Initialize OpenTofu or Terraform.
    state <command> [command] [--flags]  Work with the OpenTofu or Terraform states.
         
  FLAGS  
         
    -h --help                            Show help for this command.
    -R --repo                            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab opentofu --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-opentofu/references/commands.md

# glab opentofu help

> Help output captured from `glab opentofu --help`.

```

  Work with the OpenTofu or Terraform integration.                                                                      
         
  USAGE  
         
    glab opentofu <command> [command] [--flags]  
            
  COMMANDS  
            
    init <state> [--flags]               Initialize OpenTofu or Terraform.
    state <command> [command] [--flags]  Work with the OpenTofu or Terraform states.
         
  FLAGS  
         
    -h --help                            Show help for this command.
    -R --repo                            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## opentofu init

```

  Initialize OpenTofu or Terraform.                                                                                     
         
  USAGE  
         
    glab opentofu init <state> [--flags]                              
            
  EXAMPLES  
            
    # Initialize state with name production in working directory      
    $ glab opentofu init production                                   
                                                                      
    # Initialize state with name production in infra/ directory       
    $ glab opentofu init production -d infra/                         
                                                                      
    # Initialize state with name production with Terraform            
    $ glab opentofu init production -b terraform                      
                                                                      
    # Initialize state with name production with reconfiguring state  
    $ glab opentofu init production -- -reconfigure                   
         
  FLAGS  
         
    -b --binary     Name or path of the OpenTofu or Terraform binary to use for the initialization. (tofu)
    -d --directory  Directory of the OpenTofu or Terraform project to initialize. (.)
    -h --help       Show help for this command.
    -R --repo       Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## opentofu state

```

  Work with the OpenTofu or Terraform states.                                                                           
         
  USAGE  
         
    glab opentofu state <command> [command] [--flags]  
            
  COMMANDS  
            
    delete <state> [<serial>] [--flags]  Delete the given state or if the serial is provided only that version of the given state.
    download <state> [<serial>]          Download the given state and output as JSON to stdout.
    list                                 List states.
    lock <state>                         Lock the given state.
    unlock <state>                       Unlock the given state.
         
  FLAGS  
         
    -h --help                            Show help for this command.
    -R --repo                            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```


### glab-release/SKILL.md

---
name: glab-release
description: Manage GitLab releases including create, list, view, delete, download, and upload release assets. Use when publishing software versions, managing release notes, uploading binaries/artifacts, downloading release files, or viewing release history. Triggers on release, version, tag, publish release, release notes, download release.
---

# glab release

## Overview

```

  Manage GitLab releases.                                                                                               
         
  USAGE  
         
    glab release <command> [command] [--flags]  
            
  COMMANDS  
            
    create <tag> [<files>...] [--flags]  Create a new GitLab release, or update an existing one.
    delete <tag> [--flags]               Delete a GitLab release.
    download <tag> [--flags]             Download asset files from a GitLab release.
    list [--flags]                       List releases in a repository.
    upload <tag> [<files>...] [--flags]  Upload release asset files or links to a GitLab release.
    view <tag> [--flags]                 View information about a GitLab release.
         
  FLAGS  
         
    -h --help                            Show help for this command.
    -R --repo                            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab release --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-release/references/commands.md

# glab release help

> Help output captured from `glab release --help`.

```

  Manage GitLab releases.                                                                                               
         
  USAGE  
         
    glab release <command> [command] [--flags]  
            
  COMMANDS  
            
    create <tag> [<files>...] [--flags]  Create a new GitLab release, or update an existing one.
    delete <tag> [--flags]               Delete a GitLab release.
    download <tag> [--flags]             Download asset files from a GitLab release.
    list [--flags]                       List releases in a repository.
    upload <tag> [<files>...] [--flags]  Upload release asset files or links to a GitLab release.
    view <tag> [--flags]                 View information about a GitLab release.
         
  FLAGS  
         
    -h --help                            Show help for this command.
    -R --repo                            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## release create

```

  Create a new GitLab release for a repository, or                                                                      
  update an existing one. Requires at least the Developer role.                                                         
                                                                                                                        
  An existing release is updated with the new information you provide.                                                  
                                                                                                                        
  To create a release from an annotated Git tag:                                                                        
                                                                                                                        
  1. Create the tag locally with Git, and push the tag to GitLab.                                                       
  2. Run this command.                                                                                                  
  3. If the Git tag you specify doesn't exist, the command creates a                                                    
     release from the latest state of the default branch, and tags it                                                   
     with the tag name you specify.                                                                                     
                                                                                                                        
     To override this behavior, use `--ref`. The `ref`                                                                  
     can be a commit SHA, another tag name, or a branch name.                                                           
  4. Optional. To fetch the new tag locally after the release, run                                                      
     `git fetch --tags origin`.                                                                                         
                                                                                                                        
         
  USAGE  
         
    glab release create <tag> [<files>...] [--flags]                                                 
            
  EXAMPLES  
            
    # Create a release interactively                                                                 
    $ glab release create v1.0.1                                                                     
                                                                                                     
    # Create a release non-interactively by specifying a note                                        
    $ glab release create v1.0.1 --notes "bugfix release"                                            
                                                                                                     
    # Use release notes from a file                                                                  
    $ glab release create v1.0.1 -F changelog.md                                                     
                                                                                                     
    # Upload a release asset with a display name (type will default to 'other')                      
    $ glab release create v1.0.1 '/path/to/asset.zip#My display label'                               
                                                                                                     
    # Upload a release asset with a display name and type                                            
    $ glab release create v1.0.1 '/path/to/asset.png#My display label#image'                         
                                                                                                     
    # Upload all assets in a specified folder (types default to 'other')                             
    $ glab release create v1.0.1 ./dist/*                                                            
                                                                                                     
    # Upload all tarballs in a specified folder (types default to 'other')                           
    $ glab release create v1.0.1 ./dist/*.tar.gz                                                     
                                                                                                     
    # Create a release with assets specified as JSON object                                          
    $ glab release create v1.0.1 --assets-links='                                                    
    [                                                                                                
    {                                                                                                
    "name": "Asset1",                                                                                
    "url":"https://<domain>/some/location/1",                                                        
    "link_type": "other",                                                                            
    "direct_asset_path": "path/to/file"                                                              
    }                                                                                                
    ]'                                                                                               
                                                                                                     
    # (EXPERIMENTAL) Create a release and publish it to the GitLab CI/CD catalog                     
    # Requires the feature flag `ci_release_cli_catalog_publish_option` to be enabled                
    # for this project in your GitLab instance. Do NOT run this manually. Use it as part             
    # of a CI/CD pipeline with the "release" keyword:                                                
    #                                                                                                
    # - It retrieves components from the current repository by searching for                         
    #   `yml` files within the "templates" directory and its subdirectories.                         
    # - It fails if the feature flag `ci_release_cli_catalog_publish_option`                         
    #   is not enabled for this project in your GitLab instance.                                     
                                                                                                     
    # Components can be defined:                                                                     
                                                                                                     
    # - In single files ending in `.yml` for each component, like `templates/secret-detection.yml`.  
    # - In subdirectories containing `template.yml` files as entry points,                           
    #   for components that bundle together multiple related files. For example,                     
    #   `templates/secret-detection/template.yml`.                                                   
                                                                                                     
    $ glab release create v1.0.1 --publish-to-catalog                                                
         
  FLAGS  
         
    -a --assets-links       Json string representation of assets links. See documentation for example.
    -h --help               Show help for this command.
    -m --milestone          The title of each milestone the release is associated with. Multiple milestones can be comma-separated or specified by repeating the flag.
    -n --name               The release name or title.
    --no-close-milestone    Prevent closing milestones after creating the release.
    --no-update             Prevent updating the existing release.
    -N --notes              The release notes or description. Accepts Markdown.
    -F --notes-file         Read release notes 'file'. To read from stdin, use '-'.
    --package-name          The package name, when uploading assets to the generic package release with --use-package-registry. (release-assets)
    --publish-to-catalog    (Experimental) Publish the release to the GitLab CI/CD catalog.
    -r --ref                If the specified tag doesn't exist, create a release from the ref and tag it with the specified tag name. Accepts a commit SHA, tag name, or branch name.
    -D --released-at        Iso 8601 datetime when the release was ready. Defaults to the current datetime.
    -R --repo               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -T --tag-message        Message to use if creating a new annotated tag.
    --use-package-registry  Upload release assets to the generic package registry of the project. Overrides the GITLAB_RELEASE_ASSETS_USE_PACKAGE_REGISTRY environment variable.
```

## release delete

```

  Delete release assets to GitLab release. Requires the Maintainer role or higher.                                      
                                                                                                                        
  Deleting a release does not delete the associated tag, unless you specify `--with-tag`.                               
                                                                                                                        
         
  USAGE  
         
    glab release delete <tag> [--flags]              
            
  EXAMPLES  
            
    # Delete a release (with a confirmation prompt)  
    $ glab release delete v1.1.0                     
                                                     
    # Skip the confirmation prompt and force delete  
    $ glab release delete v1.0.1 -y                  
                                                     
    # Delete release and associated tag              
    $ glab release delete v1.0.1 --with-tag          
         
  FLAGS  
         
    -h --help      Show help for this command.
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -t --with-tag  Delete the associated tag.
    -y --yes       Skip the confirmation prompt.
```

## release download

```

  Download asset files from a GitLab release.                                                                           
                                                                                                                        
  If no tag is specified, downloads assets from the latest release.                                                     
  To specify a file name to download from the release assets, use `--asset-name`.                                       
  `--asset-name` flag accepts glob patterns.                                                                            
                                                                                                                        
         
  USAGE  
         
    glab release download <tag> [--flags]                    
            
  EXAMPLES  
            
    # Download all assets from the latest release            
    $ glab release download                                  
                                                             
    # Download all assets from the specified release tag     
    $ glab release download v1.1.0                           
                                                             
    # Download assets with names matching the glob pattern   
    $ glab release download v1.10.1 --asset-name="*.tar.gz"  
         
  FLAGS  
         
    -n --asset-name  Download only assets that match the name or a glob pattern.
    -D --dir         Directory to download the release assets to. (.)
    -h --help        Show help for this command.
    -R --repo        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## release list

```

  List releases in a repository.                                                                                        
         
  USAGE  
         
    glab release list [--flags]  
         
  FLAGS  
         
    -h --help      Show help for this command.
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## release upload

```

  Upload release assets to a GitLab release.                                                                            
                                                                                                                        
  Define the display name by appending '#' after the filename.                                                          
  The link type comes after the display name, like this: 'myfile.tar.gz#My display name#package'                        
                                                                                                                        
         
  USAGE  
         
    glab release upload <tag> [<files>...] [--flags]                           
            
  EXAMPLES  
            
    # Upload a release asset with a display name. 'Type' defaults to 'other'.  
    $ glab release upload v1.0.1 '/path/to/asset.zip#My display label'         
                                                                               
    # Upload a release asset with a display name and type.                     
    $ glab release upload v1.0.1 '/path/to/asset.png#My display label#image'   
                                                                               
    # Upload all assets in a specified folder. 'Type' defaults to 'other'.     
    $ glab release upload v1.0.1 ./dist/*                                      
                                                                               
    # Upload all tarballs in a specified folder. 'Type' defaults to 'other'.   
    $ glab release upload v1.0.1 ./dist/*.tar.gz                               
                                                                               
    # Upload release assets links specified as JSON string                     
    $ glab release upload v1.0.1 --assets-links='                              
    [                                                                          
    {                                                                          
    "name": "Asset1",                                                          
    "url":"https://<domain>/some/location/1",                                  
    "link_type": "other",                                                      
    "direct_asset_path": "path/to/file"                                        
    }                                                                          
    ]'                                                                         
         
  FLAGS  
         
    -a --assets-links       `Json` string representation of assets links, like: `--assets-links='[{"name": "Asset1", "url":"https://<domain>/some/location/1", "link_type": "other", "direct_asset_path": "path/to/file"}]'.`
    -h --help               Show help for this command.
    --package-name          The package name to use when uploading the assets to the generic package release with --use-package-registry. (release-assets)
    -R --repo               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --use-package-registry  Upload release assets to the generic package registry of the project. Alternatively to this flag you may also set the GITLAB_RELEASE_ASSETS_USE_PACKAGE_REGISTRY environment variable to either the value true or 1. The flag takes precedence over this environment variable.
```

## release view

```

  View information about a GitLab release.                                                                              
                                                                                                                        
  Without an explicit tag name argument, shows the latest release in the project.                                       
                                                                                                                        
         
  USAGE  
         
    glab release view <tag> [--flags]                 
            
  EXAMPLES  
            
    # View the latest release of a GitLab repository  
    $ glab release view                               
                                                      
    # View a release with specified tag name          
    $ glab release view v1.0.1                        
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -w --web   Open the release in the browser.
```


### glab-repo/SKILL.md

---
name: glab-repo
description: Work with GitLab repositories and projects including clone, create, fork, archive, view, update, delete, search, transfer, and member management. Use when managing repo lifecycle, forking projects, cloning repositories, searching for projects, managing collaborators, or configuring repo settings. Triggers on repository, repo, project, clone, fork, create repo, search projects, collaborators.
---

# glab repo

Work with GitLab repositories and projects.

## Quick start

```bash
# Clone a repository
glab repo clone group/project

# Create new repository
glab repo create my-new-project --public

# Fork a repository
glab repo fork upstream/project

# View repository details
glab repo view

# Search for repositories
glab repo search "keyword"
```

## Common workflows

### Starting new project

1. **Create repository:**
   ```bash
   glab repo create my-project \
     --public \
     --description "My awesome project"
   ```

2. **Clone locally:**
   ```bash
   glab repo clone my-username/my-project
   cd my-project
   ```

3. **Initialize with content:**
   ```bash
   echo "# My Project" > README.md
   git add README.md
   git commit -m "Initial commit"
   git push -u origin main
   ```

### Forking workflow

1. **Fork upstream repository:**
   ```bash
   glab repo fork upstream-group/project
   ```

2. **Clone your fork:**
   ```bash
   glab repo clone my-username/project
   cd project
   ```

3. **Add upstream remote:**
   ```bash
   git remote add upstream https://gitlab.com/upstream-group/project.git
   ```

4. **Keep fork in sync:**
   ```bash
   git fetch upstream
   git merge upstream/main
   ```

**Automated sync:**

Use the sync script for one-command fork updates:
```bash
scripts/sync-fork.sh main
scripts/sync-fork.sh develop upstream
```

This automatically: fetches → merges → pushes to origin.

### Repository management

**View repository info:**
```bash
glab repo view
glab repo view group/project  # Specific repo
glab repo view --web          # Open in browser
```

**Update repository settings:**
```bash
glab repo update \
  --description "Updated description" \
  --default-branch develop
```

**Archive repository:**
```bash
glab repo archive download main  # Downloads .tar.gz
glab repo archive download main --format zip
```

**Transfer to new namespace:**
```bash
glab repo transfer my-project --target-namespace new-group
```

**Delete repository:**
```bash
glab repo delete group/project
```

### Member management

**List collaborators:**
```bash
glab repo members list
```

**Add member:**
```bash
glab repo members add @username --access-level maintainer
```

**Remove member:**
```bash
glab repo members remove @username
```

**Update member access:**
```bash
glab repo members update @username --access-level developer
```

### Bulk operations

**Clone all repos in a group:**
```bash
glab repo clone -g my-group
```

**Search and clone:**
```bash
glab repo search "api" --per-page 10
# Then clone specific result
glab repo clone group/api-project
```

**List your repositories:**
```bash
glab repo list
glab repo list --member          # Only where you're a member
glab repo list --mine            # Only repos you own
```

## Troubleshooting

**Clone fails with permission error:**
- Verify you have access: `glab repo view group/project`
- Check authentication: `glab auth status`
- For private repos, ensure you're logged in with correct account

**Fork operation fails:**
- Check if fork already exists in your namespace
- Verify you have permission to fork (some repos disable forking)
- Try with explicit namespace: `glab repo fork --fork-path username/new-name`

**Transfer fails:**
- Verify you have owner/maintainer access
- Check target namespace exists and you have create permissions
- Some projects may have transfer protections enabled

**Group clone fails:**
- Verify group exists and you have access
- Check you have enough disk space
- Large groups may time out - clone specific repos instead

## Related Skills

**Authentication and access:**
- See `glab-auth` for login and authentication setup
- See `glab-ssh-key` for SSH key management
- See `glab-deploy-key` for deployment authentication

**Project configuration:**
- See `glab-config` for CLI defaults and settings
- See `glab-variable` for CI/CD variables

**Fork synchronization:**
- Script: `scripts/sync-fork.sh` automates upstream sync

## Command reference

For complete command documentation and all flags, see [references/commands.md](references/commands.md).

**Available commands:**
- `clone` - Clone repository or group
- `create` - Create new project
- `fork` - Fork repository
- `view` - View project details
- `update` - Update project settings
- `delete` - Delete project
- `search` - Search for projects
- `list` - List repositories
- `transfer` - Transfer to new namespace
- `archive` - Download repository archive
- `contributors` - List contributors
- `members` - Manage project members
- `mirror` - Configure repository mirroring
- `publish` - Publish project resources

### glab-repo/references/commands.md

# glab repo help

> Help output captured from `glab repo --help`.

```

  Work with GitLab repositories and projects.                                                                           
         
  USAGE  
         
    glab repo <command> [command] [--flags]  
            
  COMMANDS  
            
    archive <command> [--flags]                                                                 Get an archive of the repository.
    clone <repo>               [<dir>] [-- <gitflags>...] [<dir>] [-- <gitflags>...] [--flags]  Clone a GitLab repository or project.
    glab repo clone -g <group>                                                                                                       
    contributors [--flags]                                                                      Get repository contributors list.
    create [path] [--flags]                                                                     Create a new GitLab project/repository.
    delete <NAME> [<NAMESPACE>/] [--flags]                                                      Delete an existing project on GitLab.
    fork <repo> [--flags]                                                                       Fork a GitLab repository.
    list [--flags]                                                                              Get list of repositories.
    members <command> [command] [--flags]                                                       Manage project members.
    mirror [ID | URL | PATH] [--flags]                                                          Configure mirroring on an existing project to sync with a remote repository.
    publish <command> [command] [--flags]                                                       Publishes resources in the project.
    search [--flags]                                                                            Search for GitLab repositories and projects by name.
    transfer [repo] [--flags]                                                                   Transfer a repository to a new namespace.
    update [path] [--flags]                                                                     Update an existing GitLab project or repository.
    view [repository] [--flags]                                                                 View a project or repository.
         
  FLAGS  
         
    -h --help                                                                                   Show help for this command.
```

## repo archive

```

  Clone supports these shorthand references:                                                                            
                                                                                                                        
  - repo                                                                                                                
  - namespace/repo                                                                                                      
  - namespace/group/repo                                                                                                
                                                                                                                        
         
  USAGE  
         
    glab repo archive <command> [--flags]                     
            
  EXAMPLES  
            
    $ glab repo archive profclems/glab                        
                                                              
    # Downloads zip file of current repository                
    $ glab repo archive                                       
                                                              
    # Downloads repo zip file into mydirectory                
    $ glab repo archive profclems/glab mydirectory            
                                                              
    # Finds repo for current user and download in ZIP format  
    $ glab repo archive profclems/glab --format=zip           
         
  FLAGS  
         
    -f --format  Optional. Specify format if you want a downloaded archive: tar.gz, tar.bz2, tbz, tbz2, tb2, bz2, tar, zip. (zip)
    -h --help    Show help for this command.
    -s --sha     The commit SHA to download. A tag, branch reference, or SHA can be used. Defaults to the tip of the default branch if not specified.
```

## repo clone

```

  Clone supports these shorthand references:                                                                            
                                                                                                                        
  - repo                                                                                                                
  - namespace/repo                                                                                                      
  - org/group/repo                                                                                                      
  - project ID                                                                                                          
                                                                                                                        
         
  USAGE  
         
    glab repo clone <repo> glab repo clone -g <group> [<dir>] [-- <gitflags>...] [<dir>] [-- <gitflags>...] [--       
    flags]                                                                                                            
            
  EXAMPLES  
            
    # Clones repository into current directory                                                                        
    $ glab repo clone gitlab-org/cli                                                                                  
    $ glab repo clone https://gitlab.com/gitlab-org/cli                                                               
                                                                                                                      
    # Clones repository into 'mydirectory'                                                                            
    $ glab repo clone gitlab-org/cli mydirectory                                                                      
                                                                                                                      
    # Clones repository 'glab' for current user                                                                       
    $ glab repo clone glab                                                                                            
                                                                                                                      
    # Finds the project by the ID provided and clones it                                                              
    $ glab repo clone 4356677                                                                                         
                                                                                                                      
    # Clones all repos in a group                                                                                     
    $ glab repo clone -g everyonecancontribute --paginate                                                             
                                                                                                                      
    # Clones all non-archived repos in a group                                                                        
    $ glab repo clone -g everyonecancontribute --archived=false --paginate                                            
                                                                                                                      
    # Clones only active projects in a group                                                                          
    $ glab repo clone -g everyonecancontribute --active=true --paginate                                               
                                                                                                                      
    # Clones from a GitLab Self-Managed or GitLab Dedicated instance                                                  
    $ GITLAB_HOST=salsa.debian.org glab repo clone myrepo                                                             
         
  FLAGS  
         
    -g --group                Specify the group to clone repositories from.
    -p --preserve-namespace   Clone the repository in a subdirectory based on namespace.
    --active                  Limit by project status. When true, returns active projects. When false, returns projects that are archived or marked for deletion. Used with the --group flag.
    -a --archived             Limit by archived status. Use with '-a=false' to exclude archived repositories. Used with the --group flag.
    -G --include-subgroups    Include projects in subgroups of this group. Default is true. Used with the --group flag. (true)
    -m --mine                 Limit by projects in the group owned by the current authenticated user. Used with the --group flag.
    -v --visibility           Limit by visibility: public, internal, private. Used with the --group flag.
    -I --with-issues-enabled  Limit by projects with the issues feature enabled. Default is false. Used with the --group flag.
    -M --with-mr-enabled      Limit by projects with the merge request feature enabled. Default is false. Used with the --group flag.
    -S --with-shared          Include projects shared to this group. Default is true. Used with the --group flag. (true)
    --paginate                Make additional HTTP requests to fetch all pages of projects before cloning. Respects --per-page.
    --page                    Page number. (1)
    --per-page                Number of items to list per page. (30)
    -h --help                 Show help for this command.
```

## repo glab

```

  Work with GitLab repositories and projects.                                                                           
         
  USAGE  
         
    glab repo <command> [command] [--flags]  
            
  COMMANDS  
            
    archive <command> [--flags]                                                                 Get an archive of the repository.
    clone <repo>               [<dir>] [-- <gitflags>...] [<dir>] [-- <gitflags>...] [--flags]  Clone a GitLab repository or project.
    glab repo clone -g <group>                                                                                                       
    contributors [--flags]                                                                      Get repository contributors list.
    create [path] [--flags]                                                                     Create a new GitLab project/repository.
    delete <NAME> [<NAMESPACE>/] [--flags]                                                      Delete an existing project on GitLab.
    fork <repo> [--flags]                                                                       Fork a GitLab repository.
    list [--flags]                                                                              Get list of repositories.
    members <command> [command] [--flags]                                                       Manage project members.
    mirror [ID | URL | PATH] [--flags]                                                          Configure mirroring on an existing project to sync with a remote repository.
    publish <command> [command] [--flags]                                                       Publishes resources in the project.
    search [--flags]                                                                            Search for GitLab repositories and projects by name.
    transfer [repo] [--flags]                                                                   Transfer a repository to a new namespace.
    update [path] [--flags]                                                                     Update an existing GitLab project or repository.
    view [repository] [--flags]                                                                 View a project or repository.
         
  FLAGS  
         
    -h --help                                                                                   Show help for this command.
```

## repo contributors

```

  Get repository contributors list.                                                                                     
         
  USAGE  
         
    glab repo contributors [--flags]                       
            
  EXAMPLES  
            
    # List contributors for the current repository         
    $ glab repo contributors                               
                                                           
    # List contributors for a specific repository          
    $ glab repo contributors -R gitlab-com/www-gitlab-com  
         
  FLAGS  
         
    -h --help      Show help for this command.
    -o --order     Return contributors ordered by name, email, or commits (orders by commit date) fields. (commits)
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --sort      Sort direction for --order field: asc or desc.
```

## repo create

```

  Creates the new project with your first configured host in your `glab`                                                
  configuration. The host defaults to `GitLab.com` if not set. To set a host,                                           
  provide either:                                                                                                       
                                                                                                                        
  - A `GITLAB_HOST` environment variable.                                                                               
  - A full URL for the project.                                                                                         
                                                                                                                        
         
  USAGE  
         
    glab repo create [path] [--flags]                                           
            
  EXAMPLES  
            
    # Create a repository under your account using the current directory name.  
    $ glab repo create                                                          
                                                                                
    # Create a repository under a group using the current directory name.       
    $ glab repo create --group glab-cli                                         
                                                                                
    # Create a repository with a specific name.                                 
    $ glab repo create my-project                                               
                                                                                
    # Create a repository for a group.                                          
    $ glab repo create glab-cli/my-project                                      
                                                                                
    # Create on a host other than gitlab.com.                                   
    $ GITLAB_HOST=example.com glab repo create                                  
    $ glab repo create <host>/path/to/repository                                
         
  FLAGS  
         
    --defaultBranch   Default branch of the project. Defaults to `master` if not provided.
    -d --description  Description of the new project. Set to "-" to open an editor.
    -g --group        Namespace or group for the new project. Defaults to the current user's namespace.
    -h --help         Show help for this command.
    --internal        Make project internal: visible to any authenticated user. Default.
    -n --name         Name of the new project.
    -p --private      Make project private: visible only to project members.
    -P --public       Make project public: visible without any authentication.
    --readme          Initialize project with `README.md`.
    --remoteName      Remote name for the Git repository you're in. Defaults to `origin` if not provided. (origin)
    -s --skipGitInit  Skip run 'git init'.
    -t --tag          The list of tags for the project.
```

## repo delete

```

  Delete an existing project on GitLab.                                                                                 
                                                                                                                        
  This permanently deletes the entire project, including:                                                               
                                                                                                                        
  - The Git repository.                                                                                                 
  - Issues and merge requests.                                                                                          
  - Wiki pages.                                                                                                         
  - CI/CD pipelines and job artifacts.                                                                                  
  - Other project content and settings.                                                                                 
                                                                                                                        
  This action cannot be undone.                                                                                         
                                                                                                                        
         
  USAGE  
         
    glab repo delete <NAME> [<NAMESPACE>/] [--flags]          
            
  EXAMPLES  
            
    # Delete a personal project.                              
    $ glab repo delete dotfiles                               
                                                              
    # Delete a project in a GitLab group, or another project  
    # you have write access to:                               
    $ glab repo delete mygroup/dotfiles                       
    $ glab repo delete myorg/mynamespace/dotfiles             
         
  FLAGS  
         
    -h --help  Show help for this command.
    -y --yes   Skip the confirmation prompt and immediately delete the project.
```

## repo fork

```

  Fork a GitLab repository.                                                                                             
         
  USAGE  
         
    glab repo fork <repo> [--flags]          
            
  EXAMPLES  
            
    $ glab repo fork                         
    $ glab repo fork namespace/repo          
    $ glab repo fork namespace/repo --clone  
         
  FLAGS  
         
    -c --clone  Clone the fork. Options: true, false.
    -h --help   Show help for this command.
    -n --name   The name assigned to the new project after forking.
    -p --path   The path assigned to the new project after forking.
    --remote    Add a remote for the fork. Options: true, false.
```

## repo list

```

  Get list of repositories.                                                                                             
         
  USAGE  
         
    glab repo list [--flags]  
            
  EXAMPLES  
            
    $ glab repo list          
         
  FLAGS  
         
    -a --all                List all projects on the instance.
    --archived              Limit by archived status. Use 'false' to exclude archived repositories. Used with the '--group' flag.
    -g --group              Return repositories in only the given group.
    -h --help               Show help for this command.
    -G --include-subgroups  Include projects in subgroups of this group. Default is false. Used with the '--group' flag.
    --member                List only projects of which you are a member.
    -m --mine               List only projects you own. Default if no filters are provided.
    -o --order              Return repositories ordered by id, name, path, created_at, updated_at, similarity, star_count, last_activity_at. (last_activity_at)
    -F --output             Format output as: text, json. (text)
    -p --page               Page number. (1)
    -P --per-page           Number of items to list per page. (30)
    -s --sort               Sort direction for --order field: asc or desc.
    --starred               List only starred projects.
    -u --user               List user projects.
```

## repo members

```

  Add or remove members from a GitLab project.                                                                          
                                                                                                                        
         
  USAGE  
         
    glab repo members <command> [command] [--flags]  
            
  COMMANDS  
            
    add [--flags]     Add a member to the project.
    remove [--flags]  Remove a member from the project.
         
  FLAGS  
         
    -h --help         Show help for this command.
```

## repo mirror

```

  Configure repository mirroring for an existing GitLab project.                                                        
                                                                                                                        
  The GitLab project must already exist. This command configures mirroring                                              
  on existing projects but does not create new projects.                                                                
                                                                                                                        
  Mirror types:                                                                                                         
                                                                                                                        
  - Pull mirror: Syncs changes from an external repository to your GitLab project. The external repository is the source
  of truth. Use pull mirrors to sync from GitHub, Bitbucket, or other GitLab instances.                                 
  - Push mirror: Syncs changes from your GitLab project to an external repository. Your GitLab project is the source of 
  truth. Use push mirrors to sync to GitHub, Bitbucket, or other GitLab instances.                                      
                                                                                                                        
  Authentication:                                                                                                       
                                                                                                                        
  - For pull mirrors from private repositories, embed credentials in the URL:                                           
  `https://username:token@gitlab.example.com/org/repo`                                                                  
  - For push mirrors to private repositories, configure credentials in the GitLab UI or use SSH URLs with deploy keys.  
                                                                                                                        
         
  USAGE  
         
    glab repo mirror [ID | URL | PATH] [--flags]                                                                      
            
  EXAMPLES  
            
    # Create a project, then configure pull mirroring                                                                 
    $ glab repo create mygroup/myproject --public                                                                     
    $ glab repo mirror mygroup/myproject --direction=pull --url="https://gitlab.example.com/org/repo"                 
                                                                                                                      
    # Configure pull mirroring from a private repository                                                              
    $ glab repo mirror mygroup/myproject --direction=pull --url="https://username:token@gitlab.example.com/org/priv…  
                                                                                                                      
    # Configure pull mirroring for protected branches only                                                            
    $ glab repo mirror mygroup/myproject --direction=pull --url="https://gitlab.example.com/org/repo" --protected-b…  
                                                                                                                      
    # Configure push mirroring to another GitLab instance                                                             
    $ glab repo mirror mygroup/myproject --direction=push --url="https://gitlab-backup.example.com/backup/myproject"  
                                                                                                                      
    # Configure push mirroring and allow divergent refs                                                               
    $ glab repo mirror mygroup/myproject --direction=push --url="https://gitlab-backup.example.com/backup/repo" --a…  
         
  FLAGS  
         
    --allow-divergence         Determines if divergent refs are skipped.
    --direction                Mirror direction. Options: pull, push. (pull)
    --enabled                  Determines if the mirror is enabled. (true)
    -h --help                  Show help for this command.
    --protected-branches-only  Determines if only protected branches are mirrored.
    --url                      The target URL to which the repository is mirrored.
```

## repo publish

```

  Publishes resources in the project.                                                                                   
                                                                                                                        
  Currently only supports publishing CI/CD components to the catalog.                                                   
                                                                                                                        
         
  USAGE  
         
    glab repo publish <command> [command] [--flags]  
            
  COMMANDS  
            
    catalog <tag-name>  [Experimental] Publishes CI/CD components to the catalog.
         
  FLAGS  
         
    -h --help           Show help for this command.
```

## repo search

```

  Search for GitLab repositories and projects by name.                                                                  
         
  USAGE  
         
    glab repo search [--flags]        
            
  EXAMPLES  
            
    $ glab project search -s "title"  
    $ glab repo search -s "title"     
    $ glab project find -s "title"    
    $ glab project lookup -s "title"  
         
  FLAGS  
         
    -h --help      Show help for this command.
    -F --output    Format output as: text, json. (text)
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (20)
    -s --search    A string contained in the project name.
```

## repo transfer

```

  Transfer a repository to a new namespace.                                                                             
         
  USAGE  
         
    glab repo transfer [repo] [--flags]                                  
            
  EXAMPLES  
            
    $ glab repo transfer profclems/glab --target-namespace notprofclems  
         
  FLAGS  
         
    -h --help              Show help for this command.
    -t --target-namespace  The namespace where your project should be transferred to.
    -y --yes               Warning: Skip confirmation prompt and force transfer operation. Transfer cannot be undone.
```

## repo update

```

  Update an existing GitLab project or repository.                                                                      
         
  USAGE  
         
    glab repo update [path] [--flags]                                    
            
  EXAMPLES  
            
    # Update the description for my-project.                             
    $ glab repo update my-project --description "This project is cool."  
                                                                         
    # Update the default branch for my-project.                          
    $ glab repo update my-project --defaultBranch main                   
                                                                         
    # Archive my-project.                                                
    $ glab repo update my-project --archive                              
    $ glab repo update my-project --archive=true                         
                                                                         
    # Unarchive my-project.                                              
    $ glab repo update my-project --archive=false                        
         
  FLAGS  
         
    --archive         Whether the project should be archived.
    --defaultBranch   New default branch for the project.
    -d --description  New description for the project.
    -h --help         Show help for this command.
```

## repo view

```

  Display the description and README of a project, or open it in the browser.                                           
                                                                                                                        
         
  USAGE  
         
    glab repo view [repository] [--flags]                      
            
  EXAMPLES  
            
    # View project information for the current directory.      
    # Must be a Git repository.                                
    $ glab repo view                                           
                                                               
    # View project information of specified name.              
    # glab repo view my-project                                
    $ glab repo view user/repo                                 
    $ glab repo view group/namespace/repo                      
                                                               
    # Specify repository by full [Git] URL.                    
    $ glab repo view git@gitlab.com:user/repo.git              
    $ glab repo view https://gitlab.company.org/user/repo      
    $ glab repo view https://gitlab.company.org/user/repo.git  
         
  FLAGS  
         
    -b --branch  View a specific branch of the repository.
    -h --help    Show help for this command.
    -F --output  Format output as: text, json. (text)
    -w --web     Open a project in the browser.
```


### glab-runner-controller/SKILL.md

---
name: glab-runner-controller
description: Manage GitLab runner controllers and authentication tokens. Create, update, delete controllers; generate, rotate, and revoke tokens. Admin-only experimental feature for managing runner controller lifecycle. Triggers on runner controller, controller token, experimental runner, admin runner.
---

# glab-runner-controller

Manage GitLab runner controllers and their authentication tokens.

## ⚠️ Experimental Feature

**Status:** EXPERIMENTAL (Admin-only)
- This feature may be broken or removed without prior notice
- Use at your own risk
- Requires GitLab admin privileges
- See: https://docs.gitlab.com/policy/development_stages_support/

## What It Does

Runner controllers manage the orchestration of GitLab Runners in your infrastructure. This skill provides commands to:
- Create and configure runner controllers
- Manage controller lifecycle (list, update, delete)
- Generate and rotate authentication tokens
- Revoke compromised tokens

## Common Workflows

### Create Runner Controller

```bash
# Create with default settings
glab runner-controller create

# Create with description
glab runner-controller create --description "Production runners"

# Create enabled controller
glab runner-controller create --description "Prod" --state enabled
```

**States:**
- `disabled` - Controller exists but inactive
- `enabled` - Controller is active (default)
- `dry_run` - Test mode (no actual runner execution)

### List and View Controllers

```bash
# List all controllers
glab runner-controller list

# List with pagination
glab runner-controller list --page 2 --per-page 50

# Output as JSON
glab runner-controller list --output json
```

### Update Controller

```bash
# Update description
glab runner-controller update 42 --description "Updated name"

# Change state
glab runner-controller update 42 --state disabled

# Update both
glab runner-controller update 42 --description "Prod" --state enabled
```

### Delete Controller

```bash
# Delete with confirmation prompt
glab runner-controller delete 42

# Delete without confirmation
glab runner-controller delete 42 --force
```

## Token Management Workflows

### Token Lifecycle

**Create → Rotate → Revoke** is the typical token lifecycle for security best practices.

#### 1. Create Token

```bash
# Create token for controller 42
glab runner-controller token create 42

# Create with description
glab runner-controller token create 42 --description "production"

# Output as JSON (for automation)
glab runner-controller token create 42 --output json
```

**Important:** Save the token value immediately - it's only shown once at creation.

#### 2. List Tokens

```bash
# List all tokens for controller 42
glab runner-controller token list 42

# List as JSON
glab runner-controller token list 42 --output json

# Paginate
glab runner-controller token list 42 --page 1 --per-page 20
```

#### 3. Rotate Token

Rotation generates a new token and invalidates the old one.

```bash
# Rotate token 1 (with confirmation)
glab runner-controller token rotate 42 1

# Rotate without confirmation
glab runner-controller token rotate 42 1 --force

# Rotate and output as JSON
glab runner-controller token rotate 42 1 --force --output json
```

**Use cases:**
- Scheduled rotation (security policy compliance)
- Token compromise response
- Key rotation before employee departure

#### 4. Revoke Token

```bash
# Revoke token 1 (with confirmation)
glab runner-controller token revoke 42 1

# Revoke without confirmation
glab runner-controller token revoke 42 1 --force
```

**When to revoke:**
- Token compromised or leaked
- Controller decommissioned
- Access no longer needed

### Token Security Best Practices

1. **Rotate regularly** - Set up scheduled rotation (e.g., every 90 days)
2. **Use descriptions** - Track token purpose and owner
3. **Revoke immediately** when compromised
4. **Never commit tokens** to version control
5. **Use `--output json`** for automation (parse token value securely)

## Decision Tree: Controller State Selection

```
Do you need the controller active?
├─ Yes → --state enabled
├─ Testing configuration? → --state dry_run
└─ No (maintenance/setup) → --state disabled
```

## Troubleshooting

**"Permission denied" or "403 Forbidden":**
- Runner controller commands require GitLab admin privileges
- Verify you're authenticated as an admin user
- Check `glab auth status` to confirm current user

**"Runner controller not found":**
- Verify controller ID with `glab runner-controller list`
- Controller may have been deleted
- Check if you have access to the correct GitLab instance

**Token creation fails:**
- Ensure controller exists and is enabled
- Verify admin privileges
- Check GitLab instance version (experimental features may require recent versions)

**Token rotation shows old token still works:**
- Token invalidation may take a few seconds to propagate
- Wait 10-30 seconds and test again
- Check controller state (disabled controllers don't enforce token validation)

**Cannot delete controller:**
- Check if controller has active runners
- May need to decommission runners first
- Use `--force` to override (⚠️ destructive)

**Experimental feature not available:**
- Verify glab version: `glab version` (requires v1.83.0+)
- Check if feature flag is enabled on GitLab instance
- Confirm GitLab instance version supports runner controllers

**Pagination not working:**
- Default page size is 30
- Use `--per-page` to adjust (max varies by instance)
- Use `--page` to navigate through results

## Related Skills

**CI/CD & Runners:**
- `glab-ci` - View and manage CI/CD pipelines and jobs
- `glab-job` - Retry, cancel, view logs for individual jobs

**Repository Management:**
- `glab-repo` - Manage repositories (runner controllers are instance-level)

**Authentication:**
- `glab-auth` - Login and authentication management

## Command Reference

For complete command syntax and all available flags, see:
- [references/commands.md](references/commands.md)

### glab-runner-controller/references/commands.md

# glab runner-controller - Command Reference

Complete command syntax and help output for all runner-controller commands.

## Table of Contents

- [glab runner-controller](#glab-runner-controller)
- [Controller Management](#controller-management)
  - [create](#create)
  - [list](#list)
  - [update](#update)
  - [delete](#delete)
- [Token Management](#token-management)
  - [token create](#token-create)
  - [token list](#token-list)
  - [token rotate](#token-rotate)
  - [token revoke](#token-revoke)

---

## glab runner-controller

```
Manages runner controllers. This is an admin-only feature.

  This feature is experimental. It might be broken or removed without any prior notice.
  Read more about what experimental features mean at
  https://docs.gitlab.com/policy/development_stages_support/

  Use experimental features at your own risk.

USAGE

  glab runner-controller <command> [command] [--flags]

COMMANDS

  create [--flags]                     Create a runner controller. (EXPERIMENTAL)
  delete <id> [--flags]                Delete a runner controller. (EXPERIMENTAL)
  list [--flags]                       List runner controllers. (EXPERIMENTAL)
  token <command> [command] [--flags]  Manage runner controller tokens. (EXPERIMENTAL)
  update <id> [--flags]                Update a runner controller. (EXPERIMENTAL)

FLAGS

  -h --help                            Show help for this command.
```

---

## Controller Management

### create

```
Create a runner controller. (EXPERIMENTAL)

USAGE

  glab runner-controller create [--flags]

EXAMPLES

  # Create a runner controller with default settings
  $ glab runner-controller create

  # Create a runner controller with a description
  $ glab runner-controller create --description "My controller"

  # Create an enabled runner controller
  $ glab runner-controller create --description "Production" --state enabled

FLAGS

  -d --description  Description of the runner controller.
  -h --help         Show help for this command.
  -F --output       Format output as: text, json. (text)
  --state           State of the runner controller: disabled, enabled, dry_run.
```

### list

```
List runner controllers. (EXPERIMENTAL)

USAGE

  glab runner-controller list [--flags]

EXAMPLES

  # List all runner controllers
  $ glab runner-controller list

  # List runner controllers as JSON
  $ glab runner-controller list --output json

FLAGS

  -h --help      Show help for this command.
  -F --output    Format output as: text, json. (text)
  -p --page      Page number. (1)
  -P --per-page  Number of items per page. (30)
```

### update

```
Update a runner controller. (EXPERIMENTAL)

USAGE

  glab runner-controller update <id> [--flags]

EXAMPLES

  # Update a runner controller's description
  $ glab runner-controller update 42 --description "Updated description"

  # Update a runner controller's state
  $ glab runner-controller update 42 --state enabled

  # Update both description and state
  $ glab runner-controller update 42 --description "Production" --state enabled

FLAGS

  -d --description  Description of the runner controller.
  -h --help         Show help for this command.
  -F --output       Format output as: text, json. (text)
  --state           State of the runner controller: disabled, enabled, dry_run.
```

### delete

```
Delete a runner controller. (EXPERIMENTAL)

USAGE

  glab runner-controller delete <id> [--flags]

EXAMPLES

  # Delete a runner controller (with confirmation prompt)
  $ glab runner-controller delete 42

  # Delete a runner controller without confirmation
  $ glab runner-controller delete 42 --force

FLAGS

  -f --force  Skip confirmation prompt.
  -h --help   Show help for this command.
```

---

## Token Management

### glab runner-controller token

```
Manages runner controller tokens. This is an admin-only feature.

  This feature is experimental. It might be broken or removed without any prior notice.
  Read more about what experimental features mean at
  https://docs.gitlab.com/policy/development_stages_support/

  Use experimental features at your own risk.

USAGE

  glab runner-controller token <command> [command] [--flags]

COMMANDS

  create <controller-id> [--flags]             Create a token for a runner controller. (EXPERIMENTAL)
  list <controller-id> [--flags]               List tokens of a runner controller. (EXPERIMENTAL)
  revoke <controller-id> <token-id> [--flags]  Revoke a token from a runner controller. (EXPERIMENTAL)
  rotate <controller-id> <token-id> [--flags]  Rotate a token for a runner controller. (EXPERIMENTAL)

FLAGS

  -h --help                                    Show help for this command.
```

### token create

```
Create a token for a runner controller. (EXPERIMENTAL)

USAGE

  glab runner-controller token create <controller-id> [--flags]

EXAMPLES

  # Create a token for runner controller 42
  $ glab runner-controller token create 42

  # Create a token with a description
  $ glab runner-controller token create 42 --description "production"

  # Create a token and output as JSON
  $ glab runner-controller token create 42 --output json

FLAGS

  -d --description  Description of the token.
  -h --help         Show help for this command.
  -F --output       Format output as: text, json. (text)
```

### token list

```
List tokens of a runner controller. (EXPERIMENTAL)

USAGE

  glab runner-controller token list <controller-id> [--flags]

EXAMPLES

  # List all tokens of runner controller 42
  $ glab runner-controller token list 42

  # List tokens as JSON
  $ glab runner-controller token list 42 --output json

FLAGS

  -h --help      Show help for this command.
  -F --output    Format output as: text, json. (text)
  -p --page      Page number. (1)
  -P --per-page  Number of items per page. (30)
```

### token rotate

```
Rotate a token for a runner controller. (EXPERIMENTAL)

USAGE

  glab runner-controller token rotate <controller-id> <token-id> [--flags]

EXAMPLES

  # Rotate token 1 for runner controller 42 (with confirmation prompt)
  $ glab runner-controller token rotate 42 1

  # Rotate without confirmation
  $ glab runner-controller token rotate 42 1 --force

  # Rotate and output as JSON
  $ glab runner-controller token rotate 42 1 --force --output json

FLAGS

  -f --force   Skip confirmation prompt.
  -h --help    Show help for this command.
  -F --output  Format output as: text, json. (text)
```

### token revoke

```
Revoke a token from a runner controller. (EXPERIMENTAL)

USAGE

  glab runner-controller token revoke <controller-id> <token-id> [--flags]

EXAMPLES

  # Revoke token 1 from runner controller 42 (with confirmation prompt)
  $ glab runner-controller token revoke 42 1

  # Revoke without confirmation
  $ glab runner-controller token revoke 42 1 --force

FLAGS

  -f --force  Skip confirmation prompt.
  -h --help   Show help for this command.
```

### glab-schedule/SKILL.md

---
name: glab-schedule
description: Manage CI/CD pipeline schedules including create, list, update, delete, and run scheduled pipelines. Use when automating pipelines, setting up cron jobs, or managing scheduled builds. Triggers on schedule, scheduled pipeline, cron, pipeline schedule, automated build.
---

# glab schedule

## Overview

```

  Work with GitLab CI/CD schedules.                                                                                     
         
  USAGE  
         
    glab schedule <command> [command] [--flags]  
            
  COMMANDS  
            
    create [--flags]       Schedule a new pipeline.
    delete <id> [--flags]  Delete the schedule with the specified ID.
    list [--flags]         Get the list of schedules.
    run <id>               Run the specified scheduled pipeline.
    update <id> [--flags]  Update a pipeline schedule.
         
  FLAGS  
         
    -h --help              Show help for this command.
    -R --repo              Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab schedule --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-schedule/references/commands.md

# glab schedule help

> Help output captured from `glab schedule --help`.

```

  Work with GitLab CI/CD schedules.                                                                                     
         
  USAGE  
         
    glab schedule <command> [command] [--flags]  
            
  COMMANDS  
            
    create [--flags]       Schedule a new pipeline.
    delete <id> [--flags]  Delete the schedule with the specified ID.
    list [--flags]         Get the list of schedules.
    run <id>               Run the specified scheduled pipeline.
    update <id> [--flags]  Update a pipeline schedule.
         
  FLAGS  
         
    -h --help              Show help for this command.
    -R --repo              Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## schedule create

```

  Schedule a new pipeline.                                                                                              
         
  USAGE  
         
    glab schedule create [--flags]                                                                                    
            
  EXAMPLES  
            
    # Create a scheduled pipeline that runs every hour                                                                
    $ glab schedule create --cron "0 * * * *" --description "Describe your pipeline here" --ref "main" --variable "…  
    > Created schedule                                                                                                
         
  FLAGS  
         
    --active        Whether or not the schedule is active. (true)
    --cron          Cron interval pattern.
    --cronTimeZone  Cron timezone. (UTC)
    --description   Description of the schedule.
    -h --help       Show help for this command.
    --ref           Target branch or tag.
    -R --repo       Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --variable      Pass variables to schedule in the format <key>:<value>. Repeat flag for multiple variables.
```

## schedule delete

```

  Delete the schedule with the specified ID.                                                                            
         
  USAGE  
         
    glab schedule delete <id> [--flags]       
            
  EXAMPLES  
            
    # Delete a scheduled pipeline with ID 10  
    $ glab schedule delete 10                 
    > Deleted schedule with ID 10             
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## schedule list

```

  Get the list of schedules.                                                                                            
         
  USAGE  
         
    glab schedule list [--flags]                    
            
  EXAMPLES  
            
    # List all scheduled pipelines                  
    $ glab schedule list                            
    > Showing schedules for project gitlab-org/cli  
    > ID Description Cron Ref Active                
    > 1 Daily build 0 0 * * * main true             
    > 2 Weekly deployment 0 0 * * 0 main true       
         
  FLAGS  
         
    -h --help      Show help for this command.
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## schedule run

```

  Run the specified scheduled pipeline.                                                                                 
         
  USAGE  
         
    glab schedule run <id> [--flags]      
            
  EXAMPLES  
            
    # Run a scheduled pipeline with ID 1  
    $ glab schedule run 1                 
    > Started schedule with ID 1          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## schedule update

```

  Update a pipeline schedule.                                                                                           
         
  USAGE  
         
    glab schedule update <id> [--flags]                                                                               
            
  EXAMPLES  
            
    # Update a scheduled pipeline with ID 10                                                                          
    $ glab schedule update 10 --cron "0 * * * *" --description "Describe your pipeline here" --ref "main" --create-…  
    > Updated schedule with ID 10                                                                                     
         
  FLAGS  
         
    --active           Whether or not the schedule is active. (to not change)
    --create-variable  Pass new variables to schedule in format <key>:<value>.
    --cron             Cron interval pattern.
    --cronTimeZone     Cron timezone.
    --delete-variable  Pass variables you want to delete from schedule in format <key>.
    --description      Description of the schedule.
    -h --help          Show help for this command.
    --ref              Target branch or tag.
    -R --repo          Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --update-variable  Pass updated variables to schedule in format <key>:<value>.
```


### glab-securefile/SKILL.md

---
name: glab-securefile
description: Manage secure files for CI/CD including upload, download, list, and delete operations. Use when storing sensitive files for pipelines, managing certificates, or handling secure configuration files. Triggers on secure file, CI secrets, certificates, secure config.
---

# glab securefile

## Overview

```

  Store up to 100 files for secure use in CI/CD pipelines. Secure files are                                             
  stored outside of your project's repository, not in version control.                                                  
  It is safe to store sensitive information in these files. Both plain text                                             
  and binary files are supported, but they must be smaller than 5 MB.                                                   
                                                                                                                        
         
  USAGE  
         
    glab securefile <command> [command] [--flags]  
            
  COMMANDS  
            
    create <fileName> <inputFilePath>  Create a new project secure file.
    download <fileID> [--flags]        Download a secure file for a project.
    get <fileID>                       Get details of a project secure file. (GitLab 18.0 and later)
    list [--flags]                     List secure files for a project.
    remove <fileID> [--flags]          Remove a secure file.
         
  FLAGS  
         
    -h --help                          Show help for this command.
    -R --repo                          Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab securefile --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-securefile/references/commands.md

# glab securefile help

> Help output captured from `glab securefile --help`.

```

  Store up to 100 files for secure use in CI/CD pipelines. Secure files are                                             
  stored outside of your project's repository, not in version control.                                                  
  It is safe to store sensitive information in these files. Both plain text                                             
  and binary files are supported, but they must be smaller than 5 MB.                                                   
                                                                                                                        
         
  USAGE  
         
    glab securefile <command> [command] [--flags]  
            
  COMMANDS  
            
    create <fileName> <inputFilePath>  Create a new project secure file.
    download <fileID> [--flags]        Download a secure file for a project.
    get <fileID>                       Get details of a project secure file. (GitLab 18.0 and later)
    list [--flags]                     List secure files for a project.
    remove <fileID> [--flags]          Remove a secure file.
         
  FLAGS  
         
    -h --help                          Show help for this command.
    -R --repo                          Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## securefile create

```

  Create a new project secure file.                                                                                     
         
  USAGE  
         
    glab securefile create <fileName> <inputFilePath> [--flags]                               
            
  EXAMPLES  
            
    # Create a project secure file with the given name using the contents of the given path.  
    $ glab securefile create "newfile.txt" "securefiles/localfile.txt"                        
                                                                                              
    # Create a project secure file using the 'upload' alias.                                  
    $ glab securefile upload "newfile.txt" "securefiles/localfile.txt"                        
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## securefile download

```

  Download a secure file for a project.                                                                                 
         
  USAGE  
         
    glab securefile download <fileID> [--flags]                                                  
            
  EXAMPLES  
            
    # Download a project's secure file using the file's ID by argument or flag.                  
    $ glab securefile download 1                                                                 
    $ glab securefile download --id 1                                                            
                                                                                                 
    # Download a project's secure file using the file's ID to a given path.                      
    $ glab securefile download 1 --path="securefiles/file.txt"                                   
                                                                                                 
    # Download a project's secure file without verifying its checksum.                           
    $ glab securefile download 1 --no-verify                                                     
                                                                                                 
    # Download a project's secure file even if checksum verification fails.                      
    $ glab securefile download 1 --force-download                                                
                                                                                                 
    # Download a project's secure file using the file's name to the current directory.           
    $ glab securefile download --name my-secure-file.pem                                         
                                                                                                 
    # Download a project's secure file using the file's name to a given path.                    
    $ glab securefile download --name my-secure-file.pem --path=securefiles/some-other-name.pem  
                                                                                                 
    # Download all (limit 100) of a project's secure files.                                      
    $ glab securefile download --all                                                             
                                                                                                 
    # Download all (limit 100) of a project's secure files to a given directory.                 
    $ glab securefile download --all --output-dir secure_files/                                  
         
  FLAGS  
         
    --all             Download all (limit 100) of a project's secure files. Files are downloaded with their original name and file extension.
    --force-download  Force download file(s) even if checksum verification fails. Warning: when enabled, this setting allows the download of files that are corrupt or tampered with.
    -h --help         Show help for this command.
    --id              Id of the secure file to download.
    --name            Name of the secure file to download. Saves the file with this name, or to the path specified by --path.
    --no-verify       Do not verify the checksum of the downloaded file(s). Warning: when enabled, this setting allows the download of files that are corrupt or tampered with.
    --output-dir      Output directory for files downloaded with --all. (.)
    -p --path         Path to download the secure file to, including filename and extension. (./downloaded.tmp)
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## securefile get

```

  Get details of a project secure file. (GitLab 18.0 and later)                                                         
         
  USAGE  
         
    glab securefile get <fileID> [--flags]                            
            
  EXAMPLES  
            
    # Get details of a project's secure file using the file ID.       
    $ glab securefile get 1                                           
                                                                      
    # Get details of a project's secure file using the 'show' alias.  
    $ glab securefile show 1                                          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## securefile list

```

  List secure files for a project.                                                                                      
         
  USAGE  
         
    glab securefile list [--flags]                                  
            
  EXAMPLES  
            
    List all secure files.                                          
    - glab securefile list                                          
                                                                    
    List all secure files with 'cmd' alias.                         
    - glab securefile ls                                            
                                                                    
    List a specific page of secure files.                           
    - glab securefile list --page 2                                 
                                                                    
    List a specific page of secure files, with a custom page size.  
    - glab securefile list --page 2 --per-page 10                   
         
  FLAGS  
         
    -h --help      Show help for this command.
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## securefile remove

```

  Remove a secure file.                                                                                                 
         
  USAGE  
         
    glab securefile remove <fileID> [--flags]            
            
  EXAMPLES  
            
    Remove a project's secure file using the file's ID.  
    - glab securefile remove 1                           
                                                         
    Skip the confirmation prompt and force delete.       
    - glab securefile remove 1 -y                        
                                                         
    Remove a project's secure file with 'rm' alias.      
    - glab securefile rm 1                               
                                                         
    Remove a project's secure file with 'delete' alias.  
    - glab securefile delete 1                           
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -y --yes   Skip the confirmation prompt.
```


### glab-snippet/SKILL.md

---
name: glab-snippet
description: Create, view, update, and manage GitLab code snippets (gists). Use when sharing code snippets, creating quick examples, or managing reusable code blocks. Triggers on snippet, gist, code snippet, share code, create snippet.
---

# glab snippet

## Overview

```

  Create, view and manage snippets.                                                                                     
         
  USAGE  
         
    glab snippet <command> [command] [--flags]                                 
            
  EXAMPLES  
            
    $ glab snippet create --title "Title of the snippet" --filename "main.go"  
            
  COMMANDS  
            
    create  -t <title> <file1>                                        [<file2>...] [--flags]  Create a new snippet.
    glab snippet create  -t <title> -f <filename>  # reads from stdin                                              
         
  FLAGS  
         
    -h --help                                                                                 Show help for this command.
    -R --repo                                                                                 Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab snippet --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-snippet/references/commands.md

# glab snippet help

> Help output captured from `glab snippet --help`.

```

  Create, view and manage snippets.                                                                                     
         
  USAGE  
         
    glab snippet <command> [command] [--flags]                                 
            
  EXAMPLES  
            
    $ glab snippet create --title "Title of the snippet" --filename "main.go"  
            
  COMMANDS  
            
    create  -t <title> <file1>                                        [<file2>...] [--flags]  Create a new snippet.
    glab snippet create  -t <title> -f <filename>  # reads from stdin                                              
         
  FLAGS  
         
    -h --help                                                                                 Show help for this command.
    -R --repo                                                                                 Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## snippet create

```

  Create a new snippet.                                                                                                 
         
  USAGE  
         
    glab snippet create -t <title> <file1> glab snippet create -t <title> -                                           
    f <filename> # reads from stdin [<file2>...] [--flags]                                                            
            
  EXAMPLES  
            
    $ glab snippet create script.py --title "Title of the snippet"                                                    
    $ echo "package main" | glab snippet new --title "Title of the snippet" --filename "main.go"                      
    $ glab snippet create -t Title -f "different.go" -d Description main.go                                           
    $ glab snippet create -t Title -f "different.go" -d Description --filename different.go main.go                   
    $ glab snippet create --personal --title "Personal snippet" script.py                                             
         
  FLAGS  
         
    -d --description  Description of the snippet. Set to "-" to open an editor.
    -f --filename     Filename of the snippet in GitLab.
    -h --help         Show help for this command.
    -p --personal     Create a personal snippet.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -t --title        (Required) Title of the snippet.
    -v --visibility   Limit by visibility: 'public', 'internal', or 'private' (private)
```

## snippet glab

```

  Create, view and manage snippets.                                                                                     
         
  USAGE  
         
    glab snippet <command> [command] [--flags]                                 
            
  EXAMPLES  
            
    $ glab snippet create --title "Title of the snippet" --filename "main.go"  
            
  COMMANDS  
            
    create  -t <title> <file1>                                        [<file2>...] [--flags]  Create a new snippet.
    glab snippet create  -t <title> -f <filename>  # reads from stdin                                              
         
  FLAGS  
         
    -h --help                                                                                 Show help for this command.
    -R --repo                                                                                 Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```


### glab-ssh-key/SKILL.md

---
name: glab-ssh-key
description: Manage SSH keys for GitLab account including add, list, and delete operations. Use when setting up SSH authentication, managing SSH keys, or configuring Git over SSH. Triggers on SSH key, add SSH key, SSH authentication, Git SSH.
---

# glab ssh-key

## Overview

```

  Manage SSH keys registered with your GitLab account.                                                                  
         
  USAGE  
         
    glab ssh-key <command> [command] [--flags]  
            
  COMMANDS  
            
    add [key-file] [--flags]   Add an SSH key to your GitLab account.
    delete <key-id> [--flags]  Deletes a single SSH key specified by the ID.
    get <key-id> [--flags]     Returns a single SSH key specified by the ID.
    list [--flags]             Get a list of SSH keys for the currently authenticated user.
         
  FLAGS  
         
    -h --help                  Show help for this command.
    -R --repo                  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab ssh-key --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-ssh-key/references/commands.md

# glab ssh-key help

> Help output captured from `glab ssh-key --help`.

```

  Manage SSH keys registered with your GitLab account.                                                                  
         
  USAGE  
         
    glab ssh-key <command> [command] [--flags]  
            
  COMMANDS  
            
    add [key-file] [--flags]   Add an SSH key to your GitLab account.
    delete <key-id> [--flags]  Deletes a single SSH key specified by the ID.
    get <key-id> [--flags]     Returns a single SSH key specified by the ID.
    list [--flags]             Get a list of SSH keys for the currently authenticated user.
         
  FLAGS  
         
    -h --help                  Show help for this command.
    -R --repo                  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ssh-key add

```

  Creates a new SSH key owned by the currently authenticated user.                                                      
                                                                                                                        
  Requires the '--title' flag.                                                                                          
                                                                                                                        
         
  USAGE  
         
    glab ssh-key add [key-file] [--flags]                                                         
            
  EXAMPLES  
            
    # Read ssh key from stdin and upload.                                                         
    $ glab ssh-key add -t "my title"                                                              
                                                                                                  
    # Read ssh key from specified key file, upload and set the ssh key type to "authentication".  
    $ glab ssh-key add ~/.ssh/id_ed25519.pub -t "my title" --usage-type "auth"                    
         
  FLAGS  
         
    -e --expires-at  The expiration date of the SSH key. Uses ISO 8601 format: YYYY-MM-DDTHH:MM:SSZ.
    -h --help        Show help for this command.
    -R --repo        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -t --title       New SSH key's title.
    -u --usage-type  Usage scope for the key. Possible values: 'auth', 'signing' or 'auth_and_signing'. Default value: 'auth_and_signing'. (auth_and_signing)
```

## ssh-key delete

```

  Deletes a single SSH key specified by the ID.                                                                         
         
  USAGE  
         
    glab ssh-key delete <key-id> [--flags]  
            
  EXAMPLES  
            
    # Delete SSH key with ID as argument    
    $ glab ssh-key delete 7750633           
                                            
    # Interactive                           
    $ glab ssh-key delete                   
                                            
    # Interactive, with pagination          
    $ glab ssh-key delete -P 50 -p 2        
         
  FLAGS  
         
    -h --help      Show help for this command.
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ssh-key get

```

  Returns a single SSH key specified by the ID.                                                                         
         
  USAGE  
         
    glab ssh-key get <key-id> [--flags]  
            
  EXAMPLES  
            
    # Get ssh key with ID as argument    
    $ glab ssh-key get 7750633           
                                         
    # Interactive                        
    $ glab ssh-key get                   
                                         
    # Interactive, with pagination       
    $ glab ssh-key get -P 50 -p 2        
         
  FLAGS  
         
    -h --help      Show help for this command.
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (20)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## ssh-key list

```

  Get a list of SSH keys for the currently authenticated user.                                                          
         
  USAGE  
         
    glab ssh-key list [--flags]  
            
  EXAMPLES  
            
    $ glab ssh-key list          
         
  FLAGS  
         
    -h --help      Show help for this command.
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    --show-id      Shows IDs of SSH keys.
```


### glab-stack/SKILL.md

---
name: glab-stack
description: Manage stacked merge requests for complex multi-part changes. Use when creating dependent MRs, managing MR stacks, or working with multi-layer changes. Triggers on stack, stacked MRs, dependent MRs, MR stack, stacked changes.
---

# glab stack

## Overview

```

  Stacked diffs are a way of creating small changes that build upon each other to ultimately deliver a feature. This    
  kind of workflow can be used to accelerate development time by continuing to build upon your changes, while earlier   
  changes in the stack are reviewed and updated based on feedback.                                                      
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack <command> [command] [--flags]  
            
  EXAMPLES  
            
    $ glab stack create cool-new-feature      
    $ glab stack sync                         
            
  COMMANDS  
            
    amend [--flags]      Save more changes to a stacked diff. (EXPERIMENTAL)
    create               Create a new stacked diff. (EXPERIMENTAL)
    first                Moves to the first diff in the stack. (EXPERIMENTAL)
    last                 Moves to the last diff in the stack. (EXPERIMENTAL)
    list                 Lists all entries in the stack. (EXPERIMENTAL)
    move                 Moves to any selected entry in the stack. (EXPERIMENTAL)
    next                 Moves to the next diff in the stack. (EXPERIMENTAL)
    prev                 Moves to the previous diff in the stack. (EXPERIMENTAL)
    reorder              Reorder a stack of merge requests. (EXPERIMENTAL)
    save [--flags]       Save your progress within a stacked diff. (EXPERIMENTAL)
    switch <stack-name>  Switch between stacks. (EXPERIMENTAL)
    sync                 Sync and submit progress on a stacked diff. (EXPERIMENTAL)
         
  FLAGS  
         
    -h --help            Show help for this command.
    -R --repo            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab stack --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-stack/references/commands.md

# glab stack help

> Help output captured from `glab stack --help`.

```

  Stacked diffs are a way of creating small changes that build upon each other to ultimately deliver a feature. This    
  kind of workflow can be used to accelerate development time by continuing to build upon your changes, while earlier   
  changes in the stack are reviewed and updated based on feedback.                                                      
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack <command> [command] [--flags]  
            
  EXAMPLES  
            
    $ glab stack create cool-new-feature      
    $ glab stack sync                         
            
  COMMANDS  
            
    amend [--flags]      Save more changes to a stacked diff. (EXPERIMENTAL)
    create               Create a new stacked diff. (EXPERIMENTAL)
    first                Moves to the first diff in the stack. (EXPERIMENTAL)
    last                 Moves to the last diff in the stack. (EXPERIMENTAL)
    list                 Lists all entries in the stack. (EXPERIMENTAL)
    move                 Moves to any selected entry in the stack. (EXPERIMENTAL)
    next                 Moves to the next diff in the stack. (EXPERIMENTAL)
    prev                 Moves to the previous diff in the stack. (EXPERIMENTAL)
    reorder              Reorder a stack of merge requests. (EXPERIMENTAL)
    save [--flags]       Save your progress within a stacked diff. (EXPERIMENTAL)
    switch <stack-name>  Switch between stacks. (EXPERIMENTAL)
    sync                 Sync and submit progress on a stacked diff. (EXPERIMENTAL)
         
  FLAGS  
         
    -h --help            Show help for this command.
    -R --repo            Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack amend

```

  Add more changes to an existing stacked diff.                                                                         
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack amend [--flags]                          
            
  EXAMPLES  
            
    $ glab stack amend modifiedfile                     
    $ glab stack amend . -m "fixed a function"          
    $ glab stack amend newfile -d "forgot to add this"  
         
  FLAGS  
         
    -d --description  A description of the change
    -h --help         Show help for this command.
    -m --message      Alias for the description flag
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack create

```

  Create a new stacked diff. Adds metadata to your `./.git/stacked` directory.                                          
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack create [--flags]           
            
  EXAMPLES  
            
    $ glab stack create cool-new-feature  
    $ glab stack new cool-new-feature     
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack first

```

  Moves to the first diff in the stack, and checks out that branch.                                                     
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack first [--flags]  
            
  EXAMPLES  
            
    $ glab stack first          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack last

```

  Moves to the last diff in the stack, and checks out that branch.                                                      
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack last [--flags]  
            
  EXAMPLES  
            
    $ glab stack last          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack list

```

  Lists all entries in the stack. To select a different revision, use a command like 'stack move'.                      
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack list [--flags]  
            
  EXAMPLES  
            
    $ glab stack list          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack move

```

  Shows a menu with a fuzzy finder to select a stack.                                                                   
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack move [--flags]  
            
  EXAMPLES  
            
    $ glab stack move          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack next

```

  Moves to the next diff in the stack, and checks out that branch.                                                      
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack next [--flags]  
            
  EXAMPLES  
            
    $ glab stack next          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack prev

```

  Moves to the previous diff in the stack, and checks out that branch.                                                  
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack prev [--flags]  
            
  EXAMPLES  
            
    $ glab stack prev          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack reorder

```

  Reorder how the current stack's merge requests are merged.                                                            
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack reorder [--flags]  
            
  EXAMPLES  
            
    $ glab stack reorder          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack save

```

  Save your current progress with a diff on the stack.                                                                  
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack save [--flags]                  
            
  EXAMPLES  
            
    $ glab stack save added_file               
    $ glab stack save . -m "added a function"  
    $ glab stack save -m "added a function"    
         
  FLAGS  
         
    -d --description  Description of the change.
    -h --help         Show help for this command.
    -m --message      Alias for the description flag.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack switch

```

  Switch between stacks to work on another stack created with "glab stack create".                                      
  To see the list of all stacks, check the `.git/stacked/` directory.                                                   
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack switch <stack-name> [--flags]  
            
  EXAMPLES  
            
    $ glab stack switch <stack-name>          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## stack sync

```

  Sync and submit progress on a stacked diff. This command runs these steps:                                            
                                                                                                                        
  1. Optional. If working in a fork, select whether to push to the fork,                                                
     or the upstream repository.                                                                                        
  1. Pushes any amended changes to their merge requests.                                                                
  1. Rebases any changes that happened previously in the stack.                                                         
  1. Removes any branches that were already merged, or with a closed merge request.                                     
                                                                                                                        
  This feature is experimental. It might be broken or removed without any prior notice.                                 
  Read more about what experimental features mean at                                                                    
  https://docs.gitlab.com/policy/development_stages_support/                                                            
                                                                                                                        
  Use experimental features at your own risk.                                                                           
                                                                                                                        
         
  USAGE  
         
    glab stack sync [--flags]  
            
  EXAMPLES  
            
    $ glab stack sync          
         
  FLAGS  
         
    -h --help  Show help for this command.
    -R --repo  Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```


### glab-token/SKILL.md

---
name: glab-token
description: Manage GitLab personal access tokens and project access tokens. Use when creating tokens, revoking access, or managing API authentication. Triggers on token, access token, PAT, personal access token, API token.
---

# glab token

## Overview

```

  Manage personal, project, or group tokens                                                                             
         
  USAGE  
         
    glab token [command] [--flags]  
            
  COMMANDS  
            
    create <name> [--flags]                 Creates user, group, or project access tokens.
    list [--flags]                          List user, group, or project access tokens.
    revoke <token-name|token-id> [--flags]  Revoke user, group or project access tokens
    rotate <token-name|token-id> [--flags]  Rotate user, group, or project access tokens
         
  FLAGS  
         
    -h --help                               Show help for this command.
    -R --repo                               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab token --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-token/references/commands.md

# glab token help

> Help output captured from `glab token --help`.

```

  Manage personal, project, or group tokens                                                                             
         
  USAGE  
         
    glab token [command] [--flags]  
            
  COMMANDS  
            
    create <name> [--flags]                 Creates user, group, or project access tokens.
    list [--flags]                          List user, group, or project access tokens.
    revoke <token-name|token-id> [--flags]  Revoke user, group or project access tokens
    rotate <token-name|token-id> [--flags]  Rotate user, group, or project access tokens
         
  FLAGS  
         
    -h --help                               Show help for this command.
    -R --repo                               Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## token create

```

  Creates a new access token for a user, group, or project. Defaults to a                                               
  project access token, unless user or group name is specified.                                                         
                                                                                                                        
  The expiration date of the token is calculated by adding the duration                                                 
  (default: 30 days) to the current date, with expiration occurring at midnight                                         
  UTC on the calculated date. You can specify a different duration using days (d),                                      
  weeks (w), or hours (h), or provide an explicit end date.                                                             
                                                                                                                        
  The name of the token must be unique. The token is printed to stdout.                                                 
                                                                                                                        
  Administrators can create full-featured personal access tokens for themselves and for other users.                    
                                                                                                                        
  Non-administrators can create personal access tokens only for                                                         
  themselves (@me). These tokens must use the scope 'k8s_proxy'. For more                                               
  information, see the GitLab documentation for the                                                                     
  [User tokens API](https://docs.gitlab.com/api/user_tokens/#create-a-personal-access-token).                           
                                                                                                                        
         
  USAGE  
         
    glab token create <name> [--flags]                                                                           
            
  EXAMPLES  
            
    # Create project access token for current project (default 30 days)                                          
    $ glab token create --access-level developer --scope read_repository --scope read_registry my-project-token  
                                                                                                                 
    # Create project access token with 7 day lifetime                                                            
    $ glab token create --repo user/my-repo --access-level owner --scope api my-project-token --duration 7d      
                                                                                                                 
    # Create a group access token expiring in 2 weeks                                                            
    $ glab token create --group group/sub-group --access-level owner --scope api my-group-token --duration 2w    
                                                                                                                 
    # Create a personal access token for current user with 90 day lifetime                                       
    $ glab token create --user @me --scope k8s_proxy my-personal-token --duration 90d                            
                                                                                                                 
    # (administrator only) Create a personal access token for another user                                       
    $ glab token create --user johndoe --scope api johns-personal-token --duration 180d                          
                                                                                                                 
    # Create a token with explicit expiration date                                                               
    $ glab token create --access-level developer --scope api my-token --expires-at 2025-12-31                    
                                                                                                                 
         
  FLAGS  
         
    -A --access-level  Access level of the token: one of 'guest', 'reporter', 'developer', 'maintainer', 'owner'. (no)
    --description      Sets the token's description.
    -D --duration      Sets the token lifetime in days. Accepts: days (30d), weeks (4w), or hours in multiples of 24 (24h, 168h, 720h). Maximum: 365d. The token expires at midnight UTC on the calculated date. (30d)
    -E --expires-at    Sets the token's expiration date and time, in YYYY-MM-DD format. If not specified, --duration is used. (0001-01-01)
    -g --group         Create a group access token. Ignored if a user or repository argument is set.
    -h --help          Show help for this command.
    -F --output        Format output as 'text' for the token value, 'json' for the actual API token structure. (text)
    -R --repo          Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -S --scope         Scopes for the token. Multiple scopes can be comma-separated or specified by repeating the flag. For a list, see https://docs.gitlab.com/user/profile/personal_access_tokens/#personal-access-token-scopes. ([read_repository])
    -U --user          Create a personal access token. For the current user, use @me.
```

## token list

```

  List all tokens of a user, group, or project.                                                                         
                                                                                                                        
  The output contains the token's meta information, not the actual token value. The output format                       
  can be "JSON" or "text". The access level property is printed in human-readable form in the text                      
  output, but displays the integer value in JSON.                                                                       
                                                                                                                        
  Administrators can list tokens of other users.                                                                        
                                                                                                                        
         
  USAGE  
         
    glab token list [--flags]                                               
            
  EXAMPLES  
            
    # List the current project's access tokens                              
    $ glab token list                                                       
    $ glab token list --output json                                         
                                                                            
    # List the project access tokens of a specific project                  
    $ glab token list --repo user/my-repo                                   
                                                                            
    # List group access tokens                                              
    $ glab token list --group group/sub-group                               
                                                                            
    # List my personal access tokens                                        
    $ glab token list --user @me                                            
                                                                            
    # Administrators only: list the personal access tokens of another user  
    $ glab token list --user johndoe                                        
         
  FLAGS  
         
    -a --active  List only the active tokens.
    -g --group   List group access tokens. Ignored if a user or repository argument is set.
    -h --help    Show help for this command.
    -F --output  Format output as: text, json. text provides a readable table, json outputs the tokens with metadata. (text)
    -R --repo    Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -U --user    List personal access tokens. Use @me for the current user.
```

## token revoke

```

  Revoke an user, group or project access token. If multiple tokens with the same name exist, you can specify           
  the ID of the token.                                                                                                  
                                                                                                                        
  The output format can be either "JSON" or "text". The JSON output will show the meta information of the               
  revoked token. The normal text output is a description of the revoked token name and ID.                              
                                                                                                                        
  Administrators can revoke personal access tokens belonging to other users.                                            
                                                                                                                        
         
  USAGE  
         
    glab token revoke <token-name|token-id> [--flags]                      
            
  EXAMPLES  
            
    # Revoke a project access token of current project                     
    $ glab token revoke my-project-token                                   
                                                                           
    # Revoke a project access token of a specific project                  
    $ glab token revoke --repo user/my-repo my-project-token               
                                                                           
    # Revoke a group access token                                          
    $ glab token revoke --group group/sub-group my-group-token             
                                                                           
    # Revoke my personal access token                                      
    $ glab token revoke --user @me my-personal-token                       
                                                                           
    # Revoke a personal access token of another user (administrator only)  
    $ glab token revoke --user johndoe johns-personal-token                
                                                                           
         
  FLAGS  
         
    -g --group   Revoke group access token. Ignored if a user or repository argument is set.
    -h --help    Show help for this command.
    -F --output  Format output as: text, json. 'text' provides the name and ID of the revoked token; 'json' outputs the token with metadata. (text)
    -R --repo    Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -U --user    Revoke personal access token. Use @me for the current user.
```

## token rotate

```

  Rotate user, group, or project access token, then print the new token on stdout. If multiple tokens with              
  the same name exist, you can specify the ID of the token.                                                             
                                                                                                                        
  The expiration date of the token will be calculated by adding the duration (default 30 days) to the                   
  current date, with expiration occurring at midnight UTC on the calculated date. Alternatively you can                 
  specify a different duration using days (d), weeks (w), or hours (h), or provide an explicit end date.                
                                                                                                                        
  The output format can be either "JSON" or "text". The JSON output will show the meta information of the               
  rotated token.                                                                                                        
                                                                                                                        
  Administrators can rotate personal access tokens belonging to other users.                                            
                                                                                                                        
         
  USAGE  
         
    glab token rotate <token-name|token-id> [--flags]                              
            
  EXAMPLES  
            
    # Rotate project access token of current project (default 30 days)             
    $ glab token rotate my-project-token                                           
                                                                                   
    # Rotate project access token with explicit expiration date                    
    $ glab token rotate --repo user/repo my-project-token --expires-at 2025-08-08  
                                                                                   
    # Rotate group access token with 7 day lifetime                                
    $ glab token rotate --group group/sub-group my-group-token --duration 7d       
                                                                                   
    # Rotate personal access token with 2 week lifetime                            
    $ glab token rotate --user @me my-personal-token --duration 2w                 
                                                                                   
    # Rotate a personal access token of another user (administrator only)          
    $ glab token rotate --user johndoe johns-personal-token --duration 90d         
         
  FLAGS  
         
    -D --duration    Sets the token lifetime in days. Accepts: days (30d), weeks (4w), or hours in multiples of 24 (24h, 168h, 720h). Maximum: 365d. The token expires at midnight UTC on the calculated date. (30d)
    -E --expires-at  Sets the token's expiration date and time, in YYYY-MM-DD format. If not specified, --duration is used. (0001-01-01)
    -g --group       Rotate group access token. Ignored if a user or repository argument is set.
    -h --help        Show help for this command.
    -F --output      Format output as: text, json. 'text' provides the new token value; 'json' outputs the token with metadata. (text)
    -R --repo        Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -U --user        Rotate personal access token. Use @me for the current user.
```


### glab-user/SKILL.md

---
name: glab-user
description: View and manage GitLab user information including profile, events, and SSH keys. Use when viewing user profiles, checking user activity, or managing user settings. Triggers on user, profile, user info, view user, user activity.
---

# glab user

## Overview

```

  Interact with a GitLab user account.                                                                                  
         
  USAGE  
         
    glab user <command> [command] [--flags]  
            
  COMMANDS  
            
    events [--flags]  View user events.
         
  FLAGS  
         
    -h --help         Show help for this command.
```

## Quick start

```bash
glab user --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-user/references/commands.md

# glab user help

> Help output captured from `glab user --help`.

```

  Interact with a GitLab user account.                                                                                  
         
  USAGE  
         
    glab user <command> [command] [--flags]  
            
  COMMANDS  
            
    events [--flags]  View user events.
         
  FLAGS  
         
    -h --help         Show help for this command.
```

## user events

```

  View user events.                                                                                                     
         
  USAGE  
         
    glab user events [--flags]  
         
  FLAGS  
         
    -a --all       Get events from all projects.
    -h --help      Show help for this command.
    -F --output    Format output as: 'text', 'json'. (text)
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (30)
```


### glab-variable/SKILL.md

---
name: glab-variable
description: Manage CI/CD variables at project and group level including create, update, list, and delete operations. Use when setting environment variables for pipelines, managing secrets, or configuring CI/CD variables. Triggers on variable, CI variable, environment variable, secrets, CI/CD config.
---

# glab variable

## Overview

```

  Manage variables for a GitLab project or group.                                                                       
         
  USAGE  
         
    glab variable [command] [--flags]  
            
  COMMANDS  
            
    delete <key> [--flags]          Delete a variable for a project or group.
    export [--flags]                Export variables from a project or group.
    get <key> [--flags]             Get a variable for a project or group.
    list [--flags]                  List variables for a project or group.
    set <key> <value> [--flags]     Create a new variable for a project or group.
    update <key> <value> [--flags]  Update an existing variable for a project or group.
         
  FLAGS  
         
    -h --help                       Show help for this command.
    -R --repo                       Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## Quick start

```bash
glab variable --help
```

## Subcommands

See [references/commands.md](references/commands.md) for full `--help` output.

### glab-variable/references/commands.md

# glab variable help

> Help output captured from `glab variable --help`.

```

  Manage variables for a GitLab project or group.                                                                       
         
  USAGE  
         
    glab variable [command] [--flags]  
            
  COMMANDS  
            
    delete <key> [--flags]          Delete a variable for a project or group.
    export [--flags]                Export variables from a project or group.
    get <key> [--flags]             Get a variable for a project or group.
    list [--flags]                  List variables for a project or group.
    set <key> <value> [--flags]     Create a new variable for a project or group.
    update <key> <value> [--flags]  Update an existing variable for a project or group.
         
  FLAGS  
         
    -h --help                       Show help for this command.
    -R --repo                       Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## variable delete

```

  Delete a variable for a project or group.                                                                             
         
  USAGE  
         
    glab variable delete <key> [--flags]          
            
  EXAMPLES  
            
    $ glab variable delete VAR_NAME               
    $ glab variable delete VAR_NAME --scope=prod  
    $ glab variable delete VARNAME -g mygroup     
         
  FLAGS  
         
    -g --group  Delete variable from a group.
    -h --help   Show help for this command.
    -R --repo   Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --scope  The 'environment_scope' of the variable. Options: all (*), or specific environments. (*)
```

## variable export

```

  Export variables from a project or group.                                                                             
         
  USAGE  
         
    glab variable export [--flags]                                      
            
  EXAMPLES  
            
    $ glab variable export                                              
    $ glab variable export --per-page 1000 --page 1                     
    $ glab variable export --group gitlab-org                           
    $ glab variable export --group gitlab-org --per-page 1000 --page 1  
    $ glab variable export --output json                                
    $ glab variable export --output env                                 
    $ glab variable export --output export                              
         
  FLAGS  
         
    -g --group     Select a group or subgroup. Ignored if a repository argument is set.
    -h --help      Show help for this command.
    -F --output    Format output as: json, export, env. (json)
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (100)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --scope     The environment_scope of the variables. Values: '*' (default), or specific environments. (*)
```

## variable get

```

  Get a variable for a project or group.                                                                                
         
  USAGE  
         
    glab variable get <key> [--flags]     
            
  EXAMPLES  
            
    $ glab variable get VAR_KEY           
    $ glab variable get -g GROUP VAR_KEY  
    $ glab variable get -s SCOPE VAR_KEY  
         
  FLAGS  
         
    -g --group   Get variable for a group.
    -h --help    Show help for this command.
    -F --output  Format output as: text, json. (text)
    -R --repo    Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --scope   The environment_scope of the variable. Values: all (*), or specific environments. (*)
```

## variable list

```

  List variables for a project or group.                                                                                
         
  USAGE  
         
    glab variable list [--flags]                            
            
  EXAMPLES  
            
    $ glab variable list                                    
    $ glab variable list -i                                 
    $ glab variable list --per-page 100 --page 1            
    $ glab variable list --group gitlab-org                 
    $ glab variable list --group gitlab-org --per-page 100  
         
  FLAGS  
         
    -g --group     Select a group or subgroup. Ignored if a repository argument is set.
    -h --help      Show help for this command.
    -i --instance  Display instance variables.
    -F --output    Format output as: text, json. (text)
    -p --page      Page number. (1)
    -P --per-page  Number of items to list per page. (20)
    -R --repo      Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
```

## variable set

```

  Create a new variable for a project or group.                                                                         
         
  USAGE  
         
    glab variable set <key> <value> [--flags]                                    
            
  EXAMPLES  
            
    $ glab variable set WITH_ARG "some value"                                    
    $ glab variable set WITH_DESC "some value" --description "some description"  
    $ glab variable set FROM_FLAG -v "some value"                                
    $ glab variable set FROM_ENV_WITH_ARG "${ENV_VAR}"                           
    $ glab variable set FROM_ENV_WITH_FLAG -v"${ENV_VAR}"                        
    $ glab variable set FROM_FILE < secret.txt                                   
    $ cat file.txt | glab variable set SERVER_TOKEN                              
    $ cat token.txt | glab variable set GROUP_TOKEN -g mygroup --scope=prod      
         
  FLAGS  
         
    -d --description  Set description of a variable.
    -g --group        Set variable for a group.
    -h --help         Show help for this command.
    --hidden          Whether the variable is hidden.
    -m --masked       Whether the variable is masked.
    -p --protected    Whether the variable is protected.
    -r --raw          Whether the variable is treated as a raw string.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --scope        The environment_scope of the variable. Values: all (*), or specific environments. (*)
    -t --type         The type of a variable: env_var, file. (env_var)
    -v --value        The value of a variable.
```

## variable update

```

  Update an existing variable for a project or group.                                                                   
         
  USAGE  
         
    glab variable update <key> <value> [--flags]                                
            
  EXAMPLES  
            
    $ glab variable update WITH_ARG "some value"                                
    $ glab variable update FROM_FLAG -v "some value"                            
    $ glab variable update FROM_ENV_WITH_ARG "${ENV_VAR}"                       
    $ glab variable update FROM_ENV_WITH_FLAG -v"${ENV_VAR}"                    
    $ glab variable update FROM_FILE < secret.txt                               
    $ cat file.txt | glab variable update SERVER_TOKEN                          
    $ cat token.txt | glab variable update GROUP_TOKEN -g mygroup --scope=prod  
         
  FLAGS  
         
    -d --description  Set description of a variable.
    -g --group        Set variable for a group.
    -h --help         Show help for this command.
    -m --masked       Whether the variable is masked.
    -p --protected    Whether the variable is protected.
    -r --raw          Whether the variable is treated as a raw string.
    -R --repo         Select another repository. Can use either `OWNER/REPO` or `GROUP/NAMESPACE/REPO` format. Also accepts full URL or Git URL.
    -s --scope        The environment_scope of the variable. Values: all (*), or specific environments. (*)
    -t --type         The type of a variable: env_var, file. (env_var)
    -v --value        The value of a variable.
```


### glab-version/SKILL.md

---
name: glab-version
description: Display glab CLI version information and build details. Use when checking installed glab version or troubleshooting installation issues. Triggers on version, glab version, check version, CLI version.
---

# glab version

## Overview

```

  Show version information for glab.                                                                                    
         
  USAGE  
         
    glab version [--flags]  
         
  FLAGS  
         
    -h --help  Show help for this command.
```

## Quick start

```bash
glab version --help
```

## Subcommands

This command has no subcommands.

### scripts/README-inline-comments.md

# GitLab Inline Comment Automation

## Overview

The `add-inline-comment.sh` script enables posting inline code review comments to GitLab merge requests at specific file lines. This is more effective than general MR comments because developers can see feedback directly in context without hunting through code.

## Why Use Inline Comments?

**Problem:** GitLab's native `glab mr note` command only creates general MR comments. When reviewing code, you often want to comment on specific lines, but there's no built-in glab command for this.

**Solution:** This script uses the GitLab Discussions API to post inline comments with proper position data (file path, line number, and commit SHAs).

**Benefits:**
- 📍 **Contextualized feedback** - Comments appear at exact line locations
- ⏱️ **Saves time** - No manual clicking in GitLab UI
- 🤖 **Enables automation** - Can be integrated into review workflows
- ✅ **Better UX** - Developers see feedback in context

## Installation

```bash
# The script is already in the gitlab-cli-skills repo
cd /path/to/gitlab-cli-skills/scripts
chmod +x add-inline-comment.sh

# Optional: Add to PATH for global access
ln -s $(pwd)/add-inline-comment.sh ~/.local/bin/add-inline-comment
```

## Requirements

- **glab CLI** - Configured and authenticated (`glab auth login`)
- **jq** - For JSON parsing (`apt install jq` or `brew install jq`)
- **curl** - For API calls (usually pre-installed)

## Usage

```bash
add-inline-comment.sh <repo> <mr_iid> <file_path> <line_number> <comment_text>
```

### Parameters

| Parameter | Description | Example |
|-----------|-------------|---------|
| `repo` | Repository path | `owner/repo` |
| `mr_iid` | Merge request IID (numeric) | `42` |
| `file_path` | File path relative to repo root | `src/main.js` |
| `line_number` | Line number in NEW version | `100` |
| `comment_text` | Comment (supports markdown) | `Bug: Add null check` |

### Examples

**Simple comment:**
```bash
add-inline-comment.sh \
  "owner/repo" \
  "42" \
  "src/components/Button.tsx" \
  "25" \
  "Consider using a more descriptive variable name here"
```

**Bug report with markdown:**
```bash
add-inline-comment.sh \
  "owner/repo" \
  "42" \
  "src/utils/validator.js" \
  "10" \
  "**Bug**: This regex doesn't handle edge case when input is \`null\`. Add: \`if (!input) return false;\`"
```

**Multiple comments (batch review):**
```bash
#!/bin/bash
REPO="owner/repo"
MR_IID="42"

add-inline-comment.sh "$REPO" "$MR_IID" "src/api.js" 15 "Add error handling"
add-inline-comment.sh "$REPO" "$MR_IID" "src/api.js" 22 "Use async/await instead of .then()"
add-inline-comment.sh "$REPO" "$MR_IID" "src/types.ts" 8 "Missing JSDoc comment"
```

## How It Works

1. **Extracts GitLab token** from `~/.config/glab-cli/config.yml`
2. **Fetches MR metadata** via `glab api` to get:
   - Project ID
   - Base SHA (target branch commit)
   - Head SHA (source branch commit)
   - Start SHA (merge base commit)
3. **Builds JSON payload** with position data:
   ```json
   {
     "body": "Comment text",
     "position": {
       "base_sha": "abc123...",
       "head_sha": "def456...",
       "start_sha": "abc123...",
       "position_type": "text",
       "new_path": "src/file.js",
       "new_line": 42
     }
   }
   ```
4. **Posts to GitLab API** via `curl` (using `glab api` doesn't work for nested JSON)
5. **Validates response** - Checks that note type is `DiffNote` (inline) not `DiscussionNote` (general)

## Output

### Success Output

```
✅ Success!
Discussion ID: abc123...
Note ID: 3106970438
Note Type: DiffNote
Inline: true

✅ Inline comment posted successfully at src/main.js:42
URL: https://gitlab.com/owner/repo/-/merge_requests/42#note_3106970438
```

The script also outputs the full JSON response for programmatic use.

### Error Output

```
❌ Error: HTTP 400
{
  "message": "400 Bad request - Position is invalid"
}
```

Common errors:
- **400 Bad Request** - Line number doesn't exist in diff
- **401 Unauthorized** - Token invalid or expired
- **404 Not Found** - MR or repo doesn't exist

## Troubleshooting

### "Could not extract GitLab token"

**Cause:** glab CLI not authenticated or config file missing.

**Fix:**
```bash
glab auth login
glab auth status  # Verify authentication
```

### "Position is invalid"

**Cause:** Line number doesn't exist in the file diff.

**Fix:**
- Verify the line number exists in the **NEW** version of the file
- Check that the file was actually changed in this MR
- Use `glab mr diff <iid>` to see what lines are in the diff

### Comment appears as general, not inline

**Cause:** This shouldn't happen if the script succeeded, but if it does:
- File path might be incorrect (must be relative to repo root)
- Line number might be outside the diff range

**Debug:**
```bash
# Check the diff to see available lines
glab mr diff 42 --repo owner/repo | grep -A5 -B5 "src/file.js"
```

## Integration with Code Review Workflows

### Example: Automated Review Script

```bash
#!/bin/bash
# review-mr.sh - Automated code review helper

REPO="$1"
MR_IID="$2"

# Fetch MR diff
DIFF=$(glab mr diff "$MR_IID" --repo "$REPO")

# Check for common issues
if echo "$DIFF" | grep -q "console.log"; then
    # Find line number of console.log
    LINE=$(echo "$DIFF" | grep -n "console.log" | head -1 | cut -d: -f1)
    FILE=$(echo "$DIFF" | grep -B20 "console.log" | grep "^+++" | head -1 | cut -d/ -f2-)
    
    add-inline-comment.sh "$REPO" "$MR_IID" "$FILE" "$LINE" \
        "⚠️ Remove console.log before merging"
fi

# Check for TODO comments
if echo "$DIFF" | grep -q "TODO"; then
    # ... similar logic
fi
```

### Example: Review from Analysis Tool

```bash
#!/bin/bash
# Run ESLint and post inline comments for each issue

REPO="owner/repo"
MR_IID="42"

# Run linter and parse output
eslint src/ --format json | jq -r '.[] | "\(.filePath):\(.messages[].line) \(.messages[].message)"' | \
while IFS=: read -r file line message; do
    # Remove absolute path prefix
    rel_path="${file#/absolute/path/to/repo/}"
    
    add-inline-comment.sh "$REPO" "$MR_IID" "$rel_path" "$line" "ESLint: $message"
done
```

## Limitations

1. **Line must exist in diff** - Can only comment on lines that were added or changed in the MR
2. **File path must be exact** - Must match the path relative to repo root exactly
3. **New file lines only** - Line number refers to the NEW version (after changes)
4. **GitLab.com only** - Script uses `https://gitlab.com/api/v4/` (modify for self-hosted)

## API Reference

This script uses the [GitLab Discussions API](https://docs.gitlab.com/ee/api/discussions.html#create-a-new-thread-in-the-merge-request-diff).

**Endpoint:**
```
POST /projects/:id/merge_requests/:merge_request_iid/discussions
```

**Key fields:**
- `body` - Comment text (markdown supported)
- `position.base_sha` - Target branch commit
- `position.head_sha` - Source branch commit
- `position.new_path` - File path
- `position.new_line` - Line number

## Development

### Testing

Test on a personal repo before using on production MRs:

```bash
# Create test MR
glab mr create --title "Test MR" --repo owner/test-repo

# Post test comment
./add-inline-comment.sh \
  "owner/test-repo" \
  "1" \
  "README.md" \
  "1" \
  "TEST: This is a test inline comment"

# Verify in GitLab UI
# Delete test comment and MR when done
```

### Contributing

Improvements welcome! This script is part of [gitlab-cli-skills](https://github.com/vince-winkintel/gitlab-cli-skills).

**Ideas for enhancement:**
- Support for self-hosted GitLab instances (configurable API URL)
- Batch mode (read comments from file or stdin)
- Support for line ranges (multi-line comments)
- Integration with existing `glab-mr` review workflow

## Related Skills

- **glab-mr** - Main MR management skill
- **Code review workflows** - Documented in `glab-mr/SKILL.md`
- **CI automation** - Can be triggered from CI pipelines

## License

Same as gitlab-cli-skills: MIT License

---

**Version:** 1.0.0 (2026-02-23)  
**Tested on:** GitLab.com with glab CLI v1.48.0

### scripts/README.md

# GitLab CLI Scripts

Automation scripts for common GitLab CLI workflows.

## Available Scripts

### `mr-review-workflow.sh`

Automated MR review: checkout → run tests → approve if passed.

```bash
./scripts/mr-review-workflow.sh <MR_ID> [test_command]

# Examples
./scripts/mr-review-workflow.sh 123
./scripts/mr-review-workflow.sh 123 "pnpm test"
./scripts/mr-review-workflow.sh 123 "cargo test"
```

**What it does:**
1. Checks out the MR locally
2. Runs your test command (default: `npm test`)
3. If tests pass: adds approval comment + approves MR
4. If tests fail: adds failure comment with details

### `create-mr-from-issue.sh`

Create branch from issue with proper naming.

```bash
./scripts/create-mr-from-issue.sh <ISSUE_ID> [--create-mr]

# Examples
./scripts/create-mr-from-issue.sh 456
./scripts/create-mr-from-issue.sh 456 --create-mr  # Also creates draft MR
```

**What it does:**
1. Fetches issue title
2. Creates branch named `<issue-id>-<slugified-title>`
3. Optionally creates draft MR linked to the issue

### `ci-debug.sh`

Debug CI failures by showing failed job logs.

```bash
./scripts/ci-debug.sh <PIPELINE_ID>

# Example
./scripts/ci-debug.sh 987654
```

**What it does:**
1. Lists all failed jobs in the pipeline
2. Shows last 50 lines of each failed job's log
3. Provides next steps for debugging

### `add-inline-comment.sh`

Post inline code review comments at specific line numbers in MR diffs.

```bash
./scripts/add-inline-comment.sh <repo> <mr_iid> <file_path> <line_number> <comment_text>

# Examples
./scripts/add-inline-comment.sh owner/repo 42 "src/main.js" 100 "Bug: Add null check"
./scripts/add-inline-comment.sh owner/repo 42 "lib/util.py" 25 "**Performance**: Use dict comprehension"
```

**What it does:**
1. Fetches MR metadata (project ID, commit SHAs)
2. Posts inline comment at exact file:line location
3. Comment appears in GitLab UI directly in the diff
4. Returns URL to the comment

**Documentation:** See `scripts/README-inline-comments.md` for detailed usage and integration examples.

### `batch-label-issues.sh`

Apply label to multiple issues at once.

```bash
./scripts/batch-label-issues.sh <label> <issue_id1> [issue_id2] ...

# Examples
./scripts/batch-label-issues.sh bug 100 101 102
./scripts/batch-label-issues.sh "priority::high" 200 201
```

**What it does:**
1. Applies the specified label to all listed issues
2. Shows progress for each issue
3. Reports success/failure summary

### `sync-fork.sh`

Sync your fork with upstream repository.

```bash
./scripts/sync-fork.sh [branch] [upstream_remote]

# Examples
./scripts/sync-fork.sh                    # Syncs main with upstream
./scripts/sync-fork.sh develop            # Syncs develop with upstream
./scripts/sync-fork.sh main my-upstream   # Custom upstream remote name
```

**What it does:**
1. Fetches from upstream remote
2. Merges upstream changes into local branch
3. Pushes to your fork's origin

## Usage Tips

**Make scripts available globally:**
```bash
# Add to your PATH
export PATH="$PATH:/path/to/gitlab-cli-skills/scripts"

# Or create aliases
alias mr-review="/path/to/gitlab-cli-skills/scripts/mr-review-workflow.sh"
alias ci-debug="/path/to/gitlab-cli-skills/scripts/ci-debug.sh"
```

**Use with OpenClaw:**

The agent can execute these scripts directly:
```
"Run the MR review workflow for MR 123"
"Debug the failed CI pipeline 456789"
"Create a branch for issue 789 and draft MR"
```

## Requirements

- `glab` CLI installed and authenticated
- `git` for branch/fork operations
- Test framework for `mr-review-workflow.sh` (npm, pnpm, cargo, etc.)

## Token Efficiency

These scripts are designed for OpenClaw's progressive disclosure pattern:
- Scripts execute without loading into context
- Only script output consumes tokens
- Deterministic behavior vs AI-generated code
- Reusable across multiple tasks


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vince-winkintel",
  "slug": "gitlab-cli-skills",
  "displayName": "Gitlab Cli Skills",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1772022820329,
    "commit": "https://github.com/openclaw/skills/commit/71228a076a685740f1af8b3784ab3471dcc33eea"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1771185710823,
      "commit": "https://github.com/openclaw/skills/commit/c57476054a8f39ea5627eb87ee02e830d68ec44d"
    },
    {
      "version": "1.2.2",
      "publishedAt": 1770993193673,
      "commit": "https://github.com/openclaw/skills/commit/414e9336f30463e50077add0e083db167dc7f750"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1770961526781,
      "commit": "https://github.com/openclaw/skills/commit/9fa8c3f82462bffa157dad3540e941af700ec6bc"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770873975313,
      "commit": "https://github.com/openclaw/skills/commit/0d3a65428b406539d8283bc6d535802671ce3197"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1770696889298,
      "commit": "https://github.com/openclaw/skills/commit/1299aa8fa23d0a50fabe914a3b5461a7cf23e5c9"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1769984727873,
      "commit": "https://github.com/clawdbot/skills/commit/bf1adff447d6abed86c846f6904f48f2a5addac7"
    }
  ]
}
```

### glab-ci/templates/docker-build.yml

```yaml
image: docker:24-cli

services:
  - docker:24-dind

variables:
  DOCKER_HOST: tcp://docker:2376
  DOCKER_TLS_CERTDIR: "/certs"
  DOCKER_TLS_VERIFY: 1
  DOCKER_CERT_PATH: "$DOCKER_TLS_CERTDIR/client"
  DOCKER_DRIVER: overlay2
  IMAGE_TAG: $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA
  LATEST_TAG: $CI_REGISTRY_IMAGE:latest

stages:
  - build
  - test
  - push
  - deploy

# Build Docker image
build:image:
  stage: build
  script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
    - docker build -t $IMAGE_TAG -t $LATEST_TAG .
    - docker push $IMAGE_TAG
  only:
    - main
    - develop
    - merge_requests

# Test Docker image
test:image:
  stage: test
  needs: [build:image]
  script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
    - docker pull $IMAGE_TAG
    # Run container and test
    - docker run --rm $IMAGE_TAG npm test
  only:
    - main
    - develop
    - merge_requests

# Security scan with Trivy
security:scan:
  stage: test
  needs: [build:image]
  image: aquasec/trivy:latest
  script:
    - trivy image --exit-code 0 --severity HIGH,CRITICAL $IMAGE_TAG
  allow_failure: true
  only:
    - main
    - develop

# Push latest tag on main branch
push:latest:
  stage: push
  needs: [test:image]
  script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
    - docker pull $IMAGE_TAG
    - docker tag $IMAGE_TAG $LATEST_TAG
    - docker push $LATEST_TAG
  only:
    - main

# Tag and push release versions
push:release:
  stage: push
  needs: [test:image]
  script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
    - docker pull $IMAGE_TAG
    - docker tag $IMAGE_TAG $CI_REGISTRY_IMAGE:$CI_COMMIT_TAG
    - docker push $CI_REGISTRY_IMAGE:$CI_COMMIT_TAG
  only:
    - tags

# Deploy to staging (Kubernetes example)
deploy:staging:
  stage: deploy
  image: bitnami/kubectl:latest
  needs: [push:latest]
  script:
    - kubectl config use-context $KUBE_CONTEXT
    - kubectl set image deployment/myapp myapp=$IMAGE_TAG -n staging
    - kubectl rollout status deployment/myapp -n staging
  environment:
    name: staging
    url: https://staging.example.com
  only:
    - develop

# Deploy to production (manual approval required)
deploy:production:
  stage: deploy
  image: bitnami/kubectl:latest
  needs: [push:latest]
  script:
    - kubectl config use-context $KUBE_CONTEXT
    - kubectl set image deployment/myapp myapp=$LATEST_TAG -n production
    - kubectl rollout status deployment/myapp -n production
  environment:
    name: production
    url: https://example.com
  only:
    - main
  when: manual

# Cleanup old images (optional, scheduled separately)
cleanup:registry:
  stage: deploy
  script:
    - echo "Cleaning up old registry images..."
    # Add cleanup logic (GitLab API or registry cleanup tool)
  when: manual
  only:
    - main
```

### glab-ci/templates/nodejs-basic.yml

```yaml
image: node:20-alpine

stages:
  - install
  - lint
  - test
  - build
  - deploy

variables:
  NODE_ENV: "production"
  NPM_CONFIG_CACHE: "$CI_PROJECT_DIR/.npm"

# Cache node_modules based on lockfile
cache:
  key:
    files:
      - package-lock.json
  paths:
    - node_modules/
    - .npm/

# Install dependencies once, share with other jobs
install:
  stage: install
  script:
    - npm ci
  artifacts:
    paths:
      - node_modules/
    expire_in: 1 hour

# Run linting checks
lint:
  stage: lint
  needs: [install]
  script:
    - npm run lint
  allow_failure: false

# Run tests with coverage
test:
  stage: test
  needs: [install]
  script:
    - npm test -- --coverage
  coverage: '/Lines\s*:\s*(\d+\.\d+)%/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml
    paths:
      - coverage/
    expire_in: 30 days

# Build application
build:
  stage: build
  needs: [lint, test]
  script:
    - npm run build
  artifacts:
    paths:
      - dist/
      - .next/
    expire_in: 1 week
  only:
    - main
    - develop

# Deploy to production (manual approval required)
deploy:
  stage: deploy
  needs: [build]
  script:
    - echo "Deploying to production..."
    # Add your deployment commands here
    # Example: npm run deploy
  environment:
    name: production
    url: https://example.com
  only:
    - main
  when: manual
```

### glab-ci/templates/nodejs-multistage.yml

```yaml
image: node:20-alpine

stages:
  - install
  - lint
  - test
  - build
  - deploy

variables:
  NODE_ENV: "production"
  NPM_CONFIG_CACHE: "$CI_PROJECT_DIR/.npm"

cache:
  key:
    files:
      - package-lock.json
  paths:
    - node_modules/
    - .npm/

install:
  stage: install
  script:
    - npm ci
  artifacts:
    paths:
      - node_modules/
    expire_in: 1 hour

lint:
  stage: lint
  needs: [install]
  script:
    - npm run lint
    - npm run check-types
  allow_failure: false

test:unit:
  stage: test
  needs: [install]
  script:
    - npm run test:unit -- --coverage
  coverage: '/Lines\s*:\s*(\d+\.\d+)%/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml
    paths:
      - coverage/
    expire_in: 30 days

test:integration:
  stage: test
  needs: [install]
  script:
    - npm run test:integration
  allow_failure: false

build:
  stage: build
  needs: [lint, test:unit, test:integration]
  script:
    - npm run build
  artifacts:
    paths:
      - dist/
      - .next/
      - public/
    expire_in: 1 week

# Staging deployment (automatic on develop branch)
deploy:staging:
  stage: deploy
  needs: [build]
  script:
    - echo "Deploying to staging environment..."
    # Add staging deployment commands
    # Example: npm run deploy:staging
  environment:
    name: staging
    url: https://staging.example.com
    deployment_tier: staging
  rules:
    - if: '$CI_COMMIT_BRANCH == "develop"'

# Production deployment (manual approval on main branch)
deploy:production:
  stage: deploy
  needs: [build]
  script:
    - echo "Deploying to production environment..."
    # Add production deployment commands
    # Example: npm run deploy:production
  environment:
    name: production
    url: https://example.com
    deployment_tier: production
  rules:
    - if: '$CI_COMMIT_BRANCH == "main"'
      when: manual

# Cleanup review environments
stop:review:
  stage: deploy
  script:
    - echo "Cleaning up review environment..."
    # Add cleanup commands
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
  when: manual
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'

# Optional: Review apps for merge requests
deploy:review:
  stage: deploy
  needs: [build]
  script:
    - echo "Deploying review app for MR..."
    # Add review app deployment
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    url: https://$CI_COMMIT_REF_SLUG.review.example.com
    on_stop: stop:review
    auto_stop_in: 1 week
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
```

### scripts/add-inline-comment.sh

```shell
#!/bin/bash
# add-inline-comment.sh
# Post inline code review comments to GitLab MRs at specific line numbers
# Part of: gitlab-cli-skills
# 
# Usage: add-inline-comment.sh <repo> <mr_iid> <file_path> <line_number> <comment_text>
# Example: add-inline-comment.sh owner/repo 42 "src/File.js" 100 "Bug: This needs fixing"

set -e

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

if [ $# -lt 5 ]; then
    echo -e "${RED}Usage: $0 <repo> <mr_iid> <file_path> <line_number> <comment_text>${NC}" >&2
    echo "" >&2
    echo "Arguments:" >&2
    echo "  repo           Repository path (e.g., 'owner/repo')" >&2
    echo "  mr_iid         Merge request IID (numeric ID)" >&2
    echo "  file_path      Path to file relative to repo root" >&2
    echo "  line_number    Line number in the NEW version of the file" >&2
    echo "  comment_text   Comment text (supports markdown)" >&2
    echo "" >&2
    echo "Example:" >&2
    echo "  $0 owner/repo 42 \"src/main.js\" 100 \"Bug: Add null check here\"" >&2
    exit 1
fi

REPO="$1"
MR_IID="$2"
FILE_PATH="$3"
LINE_NUMBER="$4"
COMMENT_TEXT="$5"

# URL-encode the repo path
REPO_ENCODED=$(echo "$REPO" | sed 's/\//%2F/g')

# Extract GitLab token from glab config
GITLAB_TOKEN=$(grep "token:" ~/.config/glab-cli/config.yml | head -1 | awk '{print $NF}')

if [ -z "$GITLAB_TOKEN" ]; then
    echo -e "${RED}Error: Could not extract GitLab token from glab config${NC}" >&2
    echo "Make sure you're authenticated with: glab auth login" >&2
    exit 1
fi

# Get MR metadata to extract project ID and SHAs
echo -e "${YELLOW}Fetching MR metadata...${NC}" >&2
MR_DATA=$(glab api "/projects/$REPO_ENCODED/merge_requests/$MR_IID" 2>&1)

if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Could not fetch MR metadata${NC}" >&2
    echo "$MR_DATA" >&2
    exit 1
fi

PROJECT_ID=$(echo "$MR_DATA" | jq -r '.project_id')
BASE_SHA=$(echo "$MR_DATA" | jq -r '.diff_refs.base_sha')
HEAD_SHA=$(echo "$MR_DATA" | jq -r '.diff_refs.head_sha')
START_SHA=$(echo "$MR_DATA" | jq -r '.diff_refs.start_sha')

if [ -z "$PROJECT_ID" ] || [ "$PROJECT_ID" = "null" ]; then
    echo -e "${RED}Error: Could not get project ID from MR${NC}" >&2
    exit 1
fi

if [ -z "$BASE_SHA" ] || [ "$BASE_SHA" = "null" ]; then
    echo -e "${RED}Error: Could not get SHAs from MR diff_refs${NC}" >&2
    exit 1
fi

echo -e "${YELLOW}Project ID: $PROJECT_ID${NC}" >&2
echo -e "${YELLOW}Base SHA: ${BASE_SHA:0:8}...${NC}" >&2
echo -e "${YELLOW}Head SHA: ${HEAD_SHA:0:8}...${NC}" >&2
echo -e "${YELLOW}Target: $FILE_PATH:$LINE_NUMBER${NC}" >&2

# Escape JSON special characters in comment text
COMMENT_ESCAPED=$(echo "$COMMENT_TEXT" | jq -Rs .)

# Build JSON payload
JSON_PAYLOAD=$(cat <<EOF
{
  "body": $COMMENT_ESCAPED,
  "position": {
    "base_sha": "$BASE_SHA",
    "start_sha": "$START_SHA",
    "head_sha": "$HEAD_SHA",
    "position_type": "text",
    "new_path": "$FILE_PATH",
    "new_line": $LINE_NUMBER
  }
}
EOF
)

# Post inline comment
echo -e "${YELLOW}Posting inline comment...${NC}" >&2
RESPONSE=$(curl -s -w "\n%{http_code}" -X POST \
    "https://gitlab.com/api/v4/projects/$PROJECT_ID/merge_requests/$MR_IID/discussions" \
    -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
    -H "Content-Type: application/json" \
    -d "$JSON_PAYLOAD")

HTTP_CODE=$(echo "$RESPONSE" | tail -n 1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$HTTP_CODE" -ge 200 ] && [ "$HTTP_CODE" -lt 300 ]; then
    DISCUSSION_ID=$(echo "$BODY" | jq -r '.id')
    NOTE_ID=$(echo "$BODY" | jq -r '.notes[0].id')
    HAS_POSITION=$(echo "$BODY" | jq -r '.notes[0].position != null')
    NOTE_TYPE=$(echo "$BODY" | jq -r '.notes[0].type')
    
    echo "" >&2
    echo -e "${GREEN}✅ Success!${NC}" >&2
    echo -e "${GREEN}Discussion ID: $DISCUSSION_ID${NC}" >&2
    echo -e "${GREEN}Note ID: $NOTE_ID${NC}" >&2
    echo -e "${GREEN}Note Type: $NOTE_TYPE${NC}" >&2
    echo -e "${GREEN}Inline: $HAS_POSITION${NC}" >&2
    
    if [ "$NOTE_TYPE" = "DiffNote" ] && [ "$HAS_POSITION" = "true" ]; then
        echo "" >&2
        echo -e "${GREEN}✅ Inline comment posted successfully at $FILE_PATH:$LINE_NUMBER${NC}" >&2
        echo -e "${GREEN}URL: https://gitlab.com/$REPO/-/merge_requests/$MR_IID#note_$NOTE_ID${NC}" >&2
    else
        echo "" >&2
        echo -e "${YELLOW}⚠️  Warning: Comment was posted but may not be inline${NC}" >&2
        echo -e "${YELLOW}   Type: $NOTE_TYPE (expected: DiffNote)${NC}" >&2
        echo -e "${YELLOW}   Has position: $HAS_POSITION (expected: true)${NC}" >&2
    fi
    
    # Output JSON for programmatic use
    echo "$BODY"
else
    echo "" >&2
    echo -e "${RED}❌ Error: HTTP $HTTP_CODE${NC}" >&2
    echo "$BODY" | jq . >&2
    exit 1
fi
```

### scripts/batch-label-issues.sh

```shell
#!/bin/bash
# Batch Label Issues Script
# Automates: apply labels to multiple issues at once

set -e

LABEL="$1"
shift
ISSUE_IDS=("$@")

if [ -z "$LABEL" ] || [ ${#ISSUE_IDS[@]} -eq 0 ]; then
    echo "Usage: $0 <label> <issue_id1> [issue_id2] [issue_id3] ..."
    echo "Example: $0 bug 123 456 789"
    echo "Example: $0 'priority::high' 100 101 102"
    exit 1
fi

echo "🏷️  Applying label '$LABEL' to ${#ISSUE_IDS[@]} issue(s)..."
echo ""

SUCCESS_COUNT=0
FAIL_COUNT=0

for issue_id in "${ISSUE_IDS[@]}"; do
    echo -n "Issue #$issue_id... "
    
    if glab issue update "$issue_id" --label "$LABEL" >/dev/null 2>&1; then
        echo "✅"
        ((SUCCESS_COUNT++))
    else
        echo "❌ (failed)"
        ((FAIL_COUNT++))
    fi
done

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Summary:"
echo "  Label applied: '$LABEL'"
echo "  Successful: $SUCCESS_COUNT"
echo "  Failed: $FAIL_COUNT"
echo "  Total: ${#ISSUE_IDS[@]}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ $FAIL_COUNT -gt 0 ]; then
    echo ""
    echo "⚠️  Some issues failed. Possible reasons:"
    echo "  - Issue doesn't exist"
    echo "  - Insufficient permissions"
    echo "  - Invalid label name"
    exit 1
fi
```

### scripts/ci-debug.sh

```shell
#!/bin/bash
# CI Debug Helper Script
# Automates: find failed jobs → show logs for each

set -e

PIPELINE_ID="$1"

if [ -z "$PIPELINE_ID" ]; then
    echo "Usage: $0 <PIPELINE_ID>"
    echo "Example: $0 12345"
    echo ""
    echo "To get pipeline ID for current branch:"
    echo "  glab ci status"
    exit 1
fi

echo "🔍 Fetching pipeline #$PIPELINE_ID..."

# Get pipeline status
PIPELINE_STATUS=$(glab ci view "$PIPELINE_ID" --json status -q .status 2>/dev/null || echo "unknown")

echo "Pipeline Status: $PIPELINE_STATUS"
echo ""

# Get failed jobs
echo "🔍 Finding failed jobs..."
FAILED_JOBS=$(glab ci view "$PIPELINE_ID" --json jobs -q '.jobs[] | select(.status=="failed") | .id' 2>/dev/null)

if [ -z "$FAILED_JOBS" ]; then
    echo "✅ No failed jobs found in pipeline #$PIPELINE_ID"
    exit 0
fi

echo "❌ Failed jobs found:"
echo "$FAILED_JOBS" | while read -r job_id; do
    JOB_NAME=$(glab ci view "$PIPELINE_ID" --json jobs -q ".jobs[] | select(.id==$job_id) | .name")
    echo "  - Job #$job_id: $JOB_NAME"
done
echo ""

# Show logs for each failed job
echo "📋 Fetching logs for failed jobs..."
echo "=================================="
echo ""

echo "$FAILED_JOBS" | while read -r job_id; do
    JOB_NAME=$(glab ci view "$PIPELINE_ID" --json jobs -q ".jobs[] | select(.id==$job_id) | .name")
    
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "Job #$job_id: $JOB_NAME"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    # Get last 50 lines of log (usually contains the error)
    glab ci trace "$job_id" 2>/dev/null | tail -n 50
    
    echo ""
    echo "Full logs: glab ci trace $job_id"
    echo ""
done

echo "=================================="
echo "Summary:"
echo "  Pipeline: #$PIPELINE_ID ($PIPELINE_STATUS)"
echo "  Failed jobs: $(echo "$FAILED_JOBS" | wc -l)"
echo ""
echo "Next steps:"
echo "  - Review error messages above"
echo "  - View full logs: glab ci trace <job-id>"
echo "  - Retry failed jobs: glab ci retry <job-id>"
echo "  - Retry entire pipeline: glab ci run"
```

### scripts/create-mr-from-issue.sh

```shell
#!/bin/bash
# Create MR from Issue Script
# Automates: create branch from issue → prepare for work → create draft MR

set -e

ISSUE_ID="$1"

if [ -z "$ISSUE_ID" ]; then
    echo "Usage: $0 <ISSUE_ID>"
    echo "Example: $0 123"
    exit 1
fi

echo "📋 Fetching issue #$ISSUE_ID details..."
ISSUE_TITLE=$(glab issue view "$ISSUE_ID" --json title -q .title)

if [ -z "$ISSUE_TITLE" ]; then
    echo "❌ Could not fetch issue #$ISSUE_ID"
    exit 1
fi

# Create branch name from issue ID and title
BRANCH_NAME="$ISSUE_ID-$(echo "$ISSUE_TITLE" | tr '[:upper:]' '[:lower:]' | tr -cs '[:alnum:]' '-' | sed 's/-$//')"

echo "🌿 Creating branch: $BRANCH_NAME"
git checkout -b "$BRANCH_NAME"

echo "📝 Issue: #$ISSUE_ID - $ISSUE_TITLE"
echo ""
echo "✨ Branch created! Next steps:"
echo "   1. Make your changes"
echo "   2. Commit: git add . && git commit -m 'Fix issue #$ISSUE_ID'"
echo "   3. Push: git push -u origin $BRANCH_NAME"
echo "   4. Create MR: glab mr create --fill --related-issue $ISSUE_ID"
echo ""
echo "Or run this script with --create-mr to create a draft MR now:"
echo "   $0 $ISSUE_ID --create-mr"

if [ "$2" = "--create-mr" ]; then
    echo ""
    echo "🚀 Creating draft MR linked to issue #$ISSUE_ID..."
    
    # Create empty commit to enable MR creation
    git commit --allow-empty -m "WIP: Issue #$ISSUE_ID - $ISSUE_TITLE"
    git push -u origin "$BRANCH_NAME"
    
    glab mr create \
        --draft \
        --fill \
        --related-issue "$ISSUE_ID" \
        --label "work-in-progress"
    
    echo "✨ Draft MR created! Mark as ready when work is complete:"
    echo "   glab mr update --ready"
fi
```

### scripts/mr-review-workflow.sh

```shell
#!/bin/bash
# MR Review Workflow Script
# Automates: checkout MR → run tests → post result as comment → approve if passed

set -e

MR_ID="$1"
TEST_COMMAND="${2:-npm test}"

if [ -z "$MR_ID" ]; then
    echo "Usage: $0 <MR_ID> [test_command]"
    echo "Example: $0 123"
    echo "Example: $0 123 'pnpm test'"
    exit 1
fi

echo "🔄 Checking out MR !$MR_ID..."
glab mr checkout "$MR_ID"

echo "🧪 Running tests: $TEST_COMMAND"
if eval "$TEST_COMMAND"; then
    echo "✅ Tests passed!"
    
    echo "📝 Adding approval comment..."
    glab mr note "$MR_ID" -m "✅ Tests passed locally - approving"
    
    echo "👍 Approving MR..."
    glab mr approve "$MR_ID"
    
    echo "✨ Review complete - MR approved"
else
    echo "❌ Tests failed!"
    
    echo "📝 Adding failure comment..."
    glab mr note "$MR_ID" -m "❌ Tests failed locally - please review

Test command: \`$TEST_COMMAND\`

See output above for details."
    
    echo "⚠️  Review complete - MR not approved due to test failures"
    exit 1
fi
```

### scripts/sync-fork.sh

```shell
#!/bin/bash
# Sync Fork Script
# Automates: fetch upstream → merge into current branch → push to origin

set -e

BRANCH="${1:-main}"
UPSTREAM_REMOTE="${2:-upstream}"

echo "🔄 Syncing fork with upstream..."
echo "  Branch: $BRANCH"
echo "  Upstream remote: $UPSTREAM_REMOTE"
echo ""

# Check if upstream remote exists
if ! git remote get-url "$UPSTREAM_REMOTE" >/dev/null 2>&1; then
    echo "❌ Upstream remote '$UPSTREAM_REMOTE' not found"
    echo ""
    echo "Add upstream remote first:"
    echo "  git remote add upstream <upstream-repo-url>"
    echo ""
    echo "Example:"
    echo "  git remote add upstream https://gitlab.com/group/project.git"
    exit 1
fi

UPSTREAM_URL=$(git remote get-url "$UPSTREAM_REMOTE")
echo "Upstream: $UPSTREAM_URL"
echo ""

# Save current branch
CURRENT_BRANCH=$(git branch --show-current)

# Checkout target branch
if [ "$CURRENT_BRANCH" != "$BRANCH" ]; then
    echo "📍 Switching to $BRANCH..."
    git checkout "$BRANCH"
fi

# Fetch upstream
echo "⬇️  Fetching from upstream..."
git fetch "$UPSTREAM_REMOTE"

# Merge upstream changes
echo "🔀 Merging upstream/$BRANCH into $BRANCH..."
if git merge "$UPSTREAM_REMOTE/$BRANCH" --ff-only; then
    echo "✅ Fast-forward merge successful"
else
    echo "⚠️  Fast-forward merge failed - attempting regular merge..."
    
    if git merge "$UPSTREAM_REMOTE/$BRANCH"; then
        echo "✅ Merge successful (with merge commit)"
    else
        echo "❌ Merge failed - conflicts detected"
        echo ""
        echo "Resolve conflicts manually, then:"
        echo "  git add ."
        echo "  git commit"
        echo "  git push origin $BRANCH"
        exit 1
    fi
fi

# Push to origin
echo "⬆️  Pushing to origin/$BRANCH..."
git push origin "$BRANCH"

echo ""
echo "✨ Fork synced successfully!"
echo ""

# Return to original branch if different
if [ "$CURRENT_BRANCH" != "$BRANCH" ] && [ -n "$CURRENT_BRANCH" ]; then
    echo "📍 Returning to $CURRENT_BRANCH..."
    git checkout "$CURRENT_BRANCH"
fi

echo "Summary:"
echo "  ✅ Fetched from $UPSTREAM_REMOTE"
echo "  ✅ Merged upstream/$BRANCH into local $BRANCH"
echo "  ✅ Pushed to origin/$BRANCH"
```

