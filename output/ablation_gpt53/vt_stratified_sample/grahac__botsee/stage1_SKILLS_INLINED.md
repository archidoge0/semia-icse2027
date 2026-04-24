---
name: botsee
description: Monitor your brand's AI visibility via BotSee API
version: 0.2.5
---

# BotSee Skill

Monitor your brand's AI visibility (AI SEO/GEO) across ChatGPT, Claude, Perplexity, and Gemini. Provided by botsee.io, the AI Visibility tool for Claude Code and agents.

Commands:

**Workflow:**
- /botsee                                  - Quick status and help
- /botsee signup [--email EMAIL] [--name NAME] [--company COMPANY] [--api-key KEY] - Signup with credit card
- /botsee signup-usdc [--email EMAIL] [--name NAME] [--company COMPANY] [--no-email] - Signup with USDC on Base
- /botsee signup-pay-usdc --amount-cents N [--token TOKEN] [--payment PROOF] - Pay for USDC signup via x402
- /botsee signup-status [--token TOKEN]    - Check signup completion and save API key
- /botsee topup-usdc --amount-cents N [--payment PROOF] - Add credits with USDC on Base via x402
- /botsee create-site <domain> [--types N]   - Save custom config
- /botsee config-show                      - Display saved config
- /botsee analyze                          - Run competitive analysis
- /botsee content                          - Generate blog post from analysis

**Sites:**
- /botsee list-sites             - List all sites
- /botsee get-site [uuid]        - View site details
- /botsee create-site <domain>   - Create a new site
- /botsee archive-site [uuid]    - Archive a site

**Customer Types:**
- /botsee list-types             - List customer types
- /botsee get-type <uuid>        - View type details
- /botsee create-type <name> [desc] - Create customer type
- /botsee generate-types [count] - Generate customer types
- /botsee update-type <uuid> [name] [desc] - Update customer type
- /botsee archive-type <uuid>    - Archive customer type

**Personas:**
- /botsee list-personas [type]   - List personas (all or by type)
- /botsee get-persona <uuid>     - View persona details
- /botsee create-persona <type> <name> [desc] - Create persona
- /botsee generate-personas <type> [count] - Generate personas for type
- /botsee update-persona <uuid> [name] [desc] - Update persona
- /botsee archive-persona <uuid> - Archive persona

**Questions:**
- /botsee list-questions [persona] - List questions (all or by persona)
- /botsee get-question <uuid>    - View question details
- /botsee create-question <persona> <text> - Create question
- /botsee generate-questions <persona> [count] - Generate questions for persona
- /botsee update-question <uuid> <text> - Update question text
- /botsee delete-question <uuid> - Delete question

**Results:**
- /botsee results-competitors <uuid>    - View competitor results
- /botsee results-keywords <uuid>       - View keyword results
- /botsee results-sources <uuid>        - View source results
- /botsee results-responses <uuid>      - View all AI responses
- /botsee results-keyword-opportunities <uuid> [--threshold 0.0-1.0] [--rank-threshold N] - Questions where brand is missing or ranks poorly
- /botsee results-source-opportunities <uuid>  - Sources AI cited when brand was NOT mentioned

## Implementation

When user invokes a BotSee command, run the corresponding Python script. All commands use a single bundled script that handles API calls internally.

### /botsee (status)

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py status
```

### /botsee signup [--email EMAIL] [--name NAME] [--company COMPANY] [--api-key KEY]

**New user signup flow (credit card):**

**Step 1: Get signup URL**
```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup
```

The command prints a line like:
```
Complete signup: https://app.botsee.io/setup?token=...
```

Extract that URL and tell the user:
"To complete your BotSee signup, visit this URL: **[URL from above]**

After completing signup on that page, come back here and run /botsee signup-status."

**Step 2: Save your API key**

After completing signup on that page, run:

/botsee signup-status

The script retrieves your API key from the server automatically using your signup token.
If prompted for a token, use the token from the URL on the setup page.

### /botsee signup-usdc [--email EMAIL] [--name NAME] [--company COMPANY] [--no-email]

**USDC signup flow (x402 on Base):**

**Step 1 — Ask the user before calling the API**

When `signup-usdc` is invoked without already knowing the user's preference, ask:

> "Do you want to associate an email with this account?
> - **Yes (email)** — You'll get a setup link to verify your email and access the dashboard later
> - **No (API only)** — Skip email entirely and go straight to payment"

**Step 2a — Email path**

Call:
```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-usdc
```
(no `--no-email` flag)

The command prints a line like:
```
Setup URL: https://app.botsee.io/setup?token=...
```

Extract that URL and tell the user:
"Visit this URL to enter and verify your email and read the setup instructions: **[URL from above]**

Once you've done that, come back here and we'll complete the USDC payment."

Do NOT call `signup-pay-usdc` yet. Wait for the user to confirm they've completed the setup URL step.

**Step 2b — No-email path**

Call:
```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-usdc --no-email
```

No setup URL will be returned. Immediately proceed to payment.

**Step 3 — Payment (both paths)**

After the email-path user confirms they visited the setup URL (or immediately for no-email path):

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-pay-usdc --amount-cents 250
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-status
```

**x402 flow details:**
1. `signup-usdc` creates a USDC signup token via `POST /api/v1/signup/usdc`
2. `signup-pay-usdc --amount-cents N` calls `POST /api/v1/signup/:token/pay-usdc` without a payment header → server returns 402 with payment requirements (network, amount, `payTo` address)
3. Use a wallet (Pinch, Coinbase CDP Agentic Wallet) to send USDC to the returned address
4. Retry with the payment proof: `signup-pay-usdc --amount-cents N --payment <proof>`
5. `signup-status` polls until complete and saves the API key

### /botsee signup-pay-usdc --amount-cents N [--token TOKEN] [--payment PROOF]

```bash
# Step 1: Get 402 challenge (no --payment → returns payment requirements)
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-pay-usdc --amount-cents 250

# Step 2: Retry with proof after wallet pays
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-pay-usdc --amount-cents 250 --payment <proof>
```

Omit `--payment` to get a 402 challenge with network, amount, and `payTo` address.
Include `--payment <base64-proof>` on the final retry after your wallet has made the payment.

### /botsee signup-status [--token TOKEN]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-status
```

Saves API key to `~/.botsee/config.json` automatically once signup is completed.

### /botsee topup-usdc --amount-cents N [--payment PROOF]

```bash
# Step 1: Get 402 challenge (no --payment → returns payment requirements)
python3 ~/.claude/skills/botsee/scripts/botsee.py topup-usdc --amount-cents 5000

# Step 2: Retry with proof after wallet pays
python3 ~/.claude/skills/botsee/scripts/botsee.py topup-usdc --amount-cents 5000 --payment <proof>
```

Omit `--payment` to get a 402 challenge with network, amount, and `payTo` address.
Include `--payment <base64-proof>` on the final retry after your wallet has made the payment.

### /botsee create-site <domain> [--types T] [--personas P] [--questions Q]

**Requires:** API key from `/botsee signup`

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-site <domain>
```

**Optional parameters:**
- `--types` (default: 2, range: 1-3)
- `--personas` (default: 2, range: 1-3)
- `--questions` (default: 5, range: 3-10)

**What happens:**
1. Creates a site for the domain
2. Generates customer types, personas, and questions
3. Saves configuration to workspace and user config

**Customize generation counts:**
```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-site <domain> --types 3 --personas 2 --questions 10
```

### /botsee config-show

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py config-show
```

### /botsee analyze

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py analyze
```

Starts analysis, polls until complete, then displays competitors, keywords, and sources.

### /botsee content

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py content
```

Generates blog post from latest analysis. Auto-saves to `botsee-YYYYMMDD-HHMMSS.md`.

---

## Sites Commands

### /botsee list-sites

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py list-sites
```

### /botsee get-site [uuid]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py get-site [uuid]
```

If uuid is omitted, uses the site from `~/.botsee/config.json`.

### /botsee create-site <domain>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-site <domain>
```

### /botsee archive-site [uuid]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py archive-site [uuid]
```

---

## Customer Types Commands

### /botsee list-types

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py list-types
```

### /botsee get-type <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py get-type <uuid>
```

### /botsee create-type <name> [description]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-type "Enterprise Buyers" "Large companies seeking solutions"
```

### /botsee generate-types [count]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py generate-types 3
```

Defaults to 2 if count is omitted.

### /botsee update-type <uuid> [name] [description]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py update-type <uuid> --name "New Name" --description "New description"
```

### /botsee archive-type <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py archive-type <uuid>
```

---

## Personas Commands

### /botsee list-personas [type_uuid]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py list-personas
python3 ~/.claude/skills/botsee/scripts/botsee.py list-personas <type_uuid>
```

### /botsee get-persona <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py get-persona <uuid>
```

### /botsee create-persona <type_uuid> <name> [description]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-persona <type_uuid> "Sarah Chen" "VP of Marketing at mid-sized SaaS company"
```

### /botsee generate-personas <type_uuid> [count]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py generate-personas <type_uuid> 3
```

Defaults to 2 if count is omitted.

### /botsee update-persona <uuid> [name] [description]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py update-persona <uuid> --name "New Name" --description "New description"
```

### /botsee archive-persona <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py archive-persona <uuid>
```

---

## Questions Commands

### /botsee list-questions [persona_uuid]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py list-questions
python3 ~/.claude/skills/botsee/scripts/botsee.py list-questions <persona_uuid>
```

### /botsee get-question <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py get-question <uuid>
```

### /botsee create-question <persona_uuid> <question_text>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-question <persona_uuid> "What are the best email marketing tools?"
```

### /botsee generate-questions <persona_uuid> [count]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py generate-questions <persona_uuid> 5
```

Defaults to 5 if count is omitted.

### /botsee update-question <uuid> <question_text>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py update-question <uuid> "What are the best affordable email marketing tools?"
```

### /botsee delete-question <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py delete-question <uuid>
```

---

## Results Commands

### /botsee results-competitors <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-competitors <analysis_uuid>
```

### /botsee results-keywords <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-keywords <analysis_uuid>
```

### /botsee results-sources <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-sources <analysis_uuid>
```

### /botsee results-responses <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-responses <analysis_uuid>
```

### /botsee results-keyword-opportunities <analysis_uuid> [--threshold N] [--rank-threshold N]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-keyword-opportunities <analysis_uuid>
python3 ~/.claude/skills/botsee/scripts/botsee.py results-keyword-opportunities <analysis_uuid> --threshold 0.8
python3 ~/.claude/skills/botsee/scripts/botsee.py results-keyword-opportunities <analysis_uuid> --rank-threshold 3
```

Returns questions where the brand's mention rate is below the threshold, with per-provider breakdown showing which AI models missed the brand, what rank it appeared at (if at all), and the search keywords each provider used.

- `--threshold` (0.0–1.0, default 1.0): questions where `mention_rate < threshold` qualify. At 1.0, any question not mentioned in every response is included.
- `--rank-threshold` (integer): additionally flags questions where brand appeared but at rank worse than this value.

### /botsee results-source-opportunities <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-source-opportunities <analysis_uuid>
```

Returns sources that AI cited in responses where the brand was NOT mentioned — ideal targets for content and link-building campaigns.

**Getting the Analysis UUID:**
The analysis UUID is displayed when you run `/botsee analyze`:
```
📊 Analysis started: abc-def-123
```
Copy the UUID and use it with the results commands to view detailed analysis data.

---

## Agent Usage Notes

This skill is designed for **non-interactive agent usage**. All commands accept arguments via command-line flags - no prompts or user input required.

### Key Considerations for Agents

**1. Signup Flow Requires Human Intervention**

For **new users** without an API key, the signup command creates a signup token and displays a URL:
```bash
/botsee signup
# Outputs signup URL for browser completion
```

**Agents should:**
- Use the `--api-key` flag if API key is available
- Inform user if signup is needed (cannot be completed by agent)
- Consider API key as a prerequisite for autonomous operation

**2. Async Operations with Polling**

Two commands can involve waiting/polling:
- `/botsee signup-status` (checks signup completion)
- `/botsee analyze`: up to 10 minute timeout

Commands will block until complete or timeout. No intermediate progress updates.

**3. Analysis Discovery**

To view detailed results after analysis:
1. Run `/botsee analyze` and capture the analysis UUID from output
2. Use UUID with `/botsee results-*` commands

**Recommended pattern:**
```bash
# Run analysis
output=$(/botsee analyze)
# Extract UUID (line containing "Analysis started:")
uuid=$(echo "$output" | grep "Analysis started:" | awk '{print $NF}')
# View results
/botsee results-competitors "$uuid"
```

**4. Configuration Files**

Two config files exist:
- **User config:** `~/.botsee/config.json` (API key + site UUID)
- **Workspace config:** `.context/botsee-config.json` (generation defaults, optional)

Agents can discover state via:
- `/botsee` - Shows account status
- `/botsee config-show` - Shows workspace config

**5. Credit Costs**

All operations that consume credits display remaining balance. Agents should:
- Check balance before expensive operations (`/botsee` command)
- Handle "Insufficient credits" errors gracefully
- Monitor credit usage (shown after each operation)

**Costs:**
- Setup (~75 credits with defaults 2/2/5)
- Analysis (~660 credits per run)
- Content generation (15 credits)

**6. Error Handling**

All errors exit with code 1 and print to stderr. Error messages include:
- HTTP status codes (when relevant)
- Actionable next steps
- No API key leakage (sanitized)

**7. Idempotency**

- **Safe to retry:** Status, list, get commands (read-only)
- **Not idempotent:** Create commands (will create duplicates)
- **Updates:** Require specific UUID, safe to retry

**8. Output Format**

- **CRUD operations:** JSON output for parsing
- **Workflow commands:** Human-readable formatted text
- **Status/balance:** Always displayed at command completion

### Example Agent Workflow

```bash
# 1. Check status (discover state)
/botsee

# 2. Save API key if provided by user
/botsee signup --api-key bts_live_abc123

# 3. Create a site
/botsee create-site https://example.com

# 4. Run analysis (captures UUID)
analysis_output=$(/botsee analyze)
uuid=$(echo "$analysis_output" | grep -oP '(?<=Analysis started: )\S+')

# 5. View results
/botsee results-competitors "$uuid"

# 6. Generate content
/botsee content

# 7. Check final balance
/botsee
```

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the BotSee Claude Code Skill are documented here.

## [0.2.5] - 2026-02-24

### Security

- Removed passive API key detection from SKILL.md to eliminate prompt injection vector;
  keys are now retrieved programmatically via /botsee signup-status
- Removed self-update mechanism (cmd_update, download_github_release, install_update)
  to eliminate supply chain risk from unverified GitHub downloads; updates are handled
  via the plugin marketplace

## [0.2.4] - 2026-02-22

### Added

- `results-keyword-opportunities` command: surfaces questions where your brand is missing or ranks poorly in AI responses, with per-provider breakdown, mention rates, rank data, and the exact search keywords each AI used
- `results-source-opportunities` command: returns sources AI cited in responses where your brand was NOT mentioned — ideal targets for content and link-building campaigns
- `BOTSEE_BASE_URL` environment variable override for `botsee.py`, enabling local development and staging environment testing without code changes

### Changed

- Both new opportunity commands accept an `analysis_uuid` argument consistent with other `results-*` commands
- `results-keyword-opportunities` supports `--threshold` (0.0–1.0) and `--rank-threshold` (integer) flags for tunable filtering

## [0.2.3] - 2026-02-20

### Added

- Plugin packaging structure for Claude plugin directory submission

### Fixed

- Clarified setup URL extraction instructions in signup flows to reduce user confusion during onboarding (#5)

## [0.2.2] - 2026-02-19

### Added

- Setup URL caching: signup URL is stored locally so users do not need to re-run the signup command after returning (#3)
- Improved signup error messages with clearer next-step guidance (#3)

### Changed

- Updated README with correct version numbers, pricing information, and homepage content (#4)

## [0.2.1] - 2026-02-18

### Changed

- Simplified USDC payment flow: USDC signup is now a standalone path independent of the credit card flow (#2)
- Streamlined x402 payment steps — fewer round trips required to complete USDC-based signups

## [0.2.0] - 2026-02-17

### Changed

- Full redesign for non-interactive Claude Code agent usage (#1)
- All commands now accept arguments via flags — no interactive prompts or user input required
- Updated CLI to match full API parity across sites, personas, questions, and results endpoints

## [0.1.0] - 2026-02-11

### Added

- Initial release of the BotSee Claude Code Skill
- Commands for signup (credit card and USDC/x402), site creation, analysis, and content generation
- Support for customer types, personas, and question management
- Results commands: competitors, keywords, sources, and raw AI responses

### README.md

# BotSee Skill for Claude Code

> Monitor your brand's AI visibility across ChatGPT, Claude, Perplexity, and Gemini.

**Version:** 0.2.4

BotSee is an agent-first API that delivers structured data from every major AI search engine — competitors, keywords, sources, and raw responses — programmatically, from Claude Code.

- Find competitors as AI search engines see them
- Measure share of voice vs competitors
- Identify which sources AI cites for your category
- Uncover exact search queries AI runs for your space
- Generate AI-optimized content from analysis data
- Track visibility over time with historical analysis

## Installation

Copy the entire skill directory to Claude Code:
```bash
# macOS/Linux
cp -r . ~/.claude/skills/botsee
```

Restart Claude Code or reload skills.

## Requirements

- Claude Code
- Python 3 (pre-installed on macOS)

## Quick Start (Credit Card)

```bash
# Step 1: Get signup URL (credit card flow)
/botsee signup

# Step 2: Visit the URL in browser, complete signup

# Step 3: Paste your API key in the chat
# Claude will automatically save it

# Step 4: Create site and generate content
/botsee create-site https://example.com

# Optional: Customize generation counts
/botsee create-site https://example.com --types 3 --personas 2 --questions 10

# Run analysis (~660 credits)
/botsee analyze

# Generate blog post (15 credits)
/botsee content

# Check status and balance
/botsee
```

## Quick Start (USDC on Base)

```bash
# Step 1: Create signup token for USDC flow
/botsee signup --crypto

# Step 2: Initiate USDC payment on Base
/botsee signup-pay-usdc --amount-cents 250 --from-address 0xYOUR_WALLET

# Step 3: Check completion and save API key when ready
/botsee signup-status

# Step 4: Create site and generate content
/botsee create-site https://example.com

# Optional: Customize generation counts
/botsee create-site https://example.com --types 3 --personas 2 --questions 10

# Run analysis (~660 credits)
/botsee analyze

# Generate blog post (15 credits)
/botsee content

# Check status and balance
/botsee

# Optional: Top up credits later with USDC
/botsee topup-usdc --amount-cents 5000 --from-address 0xYOUR_WALLET
```

## Example Conversational Workflow

Use these natural language prompts to guide Claude through the complete BotSee workflow:

### Prompt 1: Install & Signup
```
Install the BotSee Skill from github.com/RivalSee/botsee-skill. Then sign me up for BotSee using my email user@example.com so I can analyze how AI search engines see my product.
```

### Prompt 2: Create Site with Structure
```
Create a BotSee site for https://myproduct.com with 1 customer type, 2 personas, and 5 questions per persona. Set it up so I can run a competitive analysis.
```

### Prompt 3: Analyze & Show Competitors
```
Run a competitive analysis and show me the full list of competitors mentioned by AI search engines, including their mention percentages and what contexts they appear in.
```

### Prompt 4: Show Keywords
```
Show me all the keywords that AI search engines associate with my product category, sorted by frequency.
```

### Prompt 5: Generate Blog Titles
```
Based on those keywords and competitor insights, give me 5 compelling blog post titles that would help us compete better in AI search results.
```

### Prompt 6: Write Blog Post
```
Write a full blog post for the first title, including our competitive position, opportunities, threats, and recommended actions based on the analysis data.
```

**Total cost:** ~725 credits ($7.25 at $0.01/credit) | **Time:** ~15 minutes
**Output:** Competitor rankings with percentages, keyword frequency analysis, and strategic blog content

## Commands

### Workflow Commands

#### `/botsee`
Shows current status, balance, and available commands.

```
🤖 BotSee
━━━━━━━━━━━━━━━
💰 Credits: 1,250
🌐 Sites: 1
🔑 Key: bts_live_abc123...
```

#### `/botsee signup`
Signup for BotSee and get your API key.
Default behavior is **Signup with Credit Card** (Stripe web flow).

**New user (no API key):**
```bash
# Step 1: Get signup URL
/botsee signup

# Step 2: Visit the URL, complete signup, and paste your API key in the chat
# Claude will automatically save it for you

# Step 3: Create your site
/botsee create-site https://example.com
```

The signup flow:
1. Run `/botsee signup` to get your unique signup URL
2. Visit the URL in your browser and complete signup
3. Paste your API key in the chat (e.g., "My API key is bts_live_abc123")
4. Claude automatically saves it - you can then run `/botsee create-site`

**Optional contact info:**
```bash
/botsee signup --email you@example.com --name "Your Name" --company "Your Company"
```

Contact fields are optional - the API will use defaults if not provided.

**Existing user (has API key):**
```bash
/botsee signup --api-key bts_live_YOUR_KEY
```

Validates and saves your existing API key.

**Cost:** Free (signup doesn't consume credits)

**Signup with USDC (Base):**
```bash
# Create signup token with USDC payment method
/botsee signup --crypto

# Start USDC payment (Base mainnet)
/botsee signup-pay-usdc --amount-cents 250 --from-address 0xYOUR_WALLET

# Poll signup status (saves API key on completion)
/botsee signup-status
```

Network:
- `base-mainnet` (Chain ID 8453, production)

#### `/botsee signup-pay-usdc`
Initiate USDC payment for a signup token (`POST /api/v1/signup/:token/pay-usdc`).

```bash
/botsee signup-pay-usdc --token <setup_token> --amount-cents 5000 --from-address 0xYOUR_WALLET
```

Optional:
- `--payment <proof>` x402 `payment` header value when retrying after HTTP 402
- `--tx-hash 0x...` build transaction-based x402 payload (`txHash`) automatically
- `--asset USDC` asset value for tx-hash payload (default: `USDC`)

Transaction-hash example:
```bash
/botsee signup-pay-usdc --token <setup_token> --amount-cents 5000 --from-address 0xYOUR_WALLET --tx-hash 0xYOUR_TX_HASH
```

#### `/botsee signup-status`
Check signup status and automatically save API key when completed.

```bash
/botsee signup-status
/botsee signup-status --token <setup_token>
```

#### `/botsee topup-usdc`
Add credits via USDC on Base (`POST /api/v1/billing/topups/usdc`).

```bash
/botsee topup-usdc --amount-cents 5000 --from-address 0xYOUR_WALLET
```

Optional:
- `--payment <proof>` x402 `payment` header value when retrying after HTTP 402
- `--tx-hash 0x...` build transaction-based x402 payload (`txHash`) automatically
- `--asset USDC` asset value for tx-hash payload (default: `USDC`)

Transaction-hash example:
```bash
/botsee topup-usdc --amount-cents 5000 --from-address 0xYOUR_WALLET --tx-hash 0xYOUR_TX_HASH
```

#### `/botsee create-site <domain>`
Create site and generate content.

**Requires:** API key from `/botsee signup`

```bash
/botsee create-site https://example.com
```

The create-site command will:
1. Create a site for the domain
2. Generate customer types, personas, and questions
3. Save configuration to workspace and user config

**Customize generation counts:**
```bash
/botsee create-site https://example.com --types 3 --personas 2 --questions 10
```

**Cost:** ~75 credits with defaults (2 types, 2 personas/type, 5 questions/persona)
- Site creation: 5 credits
- Customer types: 5 credits per type
- Personas: 5 credits per persona
- Questions: 10 credits flat per persona

#### `/botsee create-site <domain>`
Save custom configuration for later use with setup.

```bash
# With defaults (2/2/5)
/botsee create-site https://example.com

# With custom values
/botsee create-site https://example.com --types 3 --personas 3 --questions 10
```

Saves to `.context/botsee-config.json`. Setup reads this config automatically.

#### `/botsee config-show`
Display saved workspace configuration.

```
📋 BotSee Configuration
━━━━━━━━━━━━━━━━━━━━━
Domain: https://example.com
Customer Types: 2
Personas per Type: 2
Questions per Persona: 5

Ready to run: /botsee setup <domain>
```

#### `/botsee analyze`
Runs competitive analysis. Starts the analysis, polls until complete, then displays competitors, keywords, and cited sources.

```
📊 Top Competitors:
  1. competitor.com - 45 mentions
  2. rival.com - 32 mentions

🔑 Top Keywords:
  • "best email marketing" (12x)
  • "affordable crm software" (8x)

📄 Top Sources:
  • techcrunch.com (5x) ⭐
  • g2.com (3x)

💰 Remaining: 265 credits
```

**Cost:** ~660 credits per run (varies by question count and models)

#### `/botsee content`
Generates blog post from latest analysis. Auto-saves to `botsee-YYYYMMDD-HHMMSS.md`.

**Cost:** 15 credits

---

### Sites Management

#### `/botsee list-sites`
List all sites in your account.

```bash
/botsee list-sites
```

#### `/botsee get-site [uuid]`
View details of a specific site. If uuid is omitted, shows the current site from config.

```bash
/botsee get-site
/botsee get-site abc-def-123
```

#### `/botsee create-site <domain>`
Create a new site. Saves the new site UUID to config.

```bash
/botsee create-site https://example.com
```

**Cost:** 5 credits (auto-generates product_name and value_proposition)

#### `/botsee archive-site [uuid]`
Archive a site. If uuid is omitted, archives the current site.

```bash
/botsee archive-site
/botsee archive-site abc-def-123
```

---

### Customer Types Management

#### `/botsee list-types`
List all customer types for the current site.

```bash
/botsee list-types
```

#### `/botsee get-type <uuid>`
View details of a specific customer type.

```bash
/botsee get-type type-uuid-123
```

#### `/botsee create-type <name> [description]`
Create a new customer type manually.

```bash
/botsee create-type "Enterprise Buyers" "Large companies seeking solutions"
```

**Cost:** 5 credits

#### `/botsee generate-types [count]`
Generate customer types using AI. Defaults to 2.

```bash
/botsee generate-types
/botsee generate-types 3
```

**Cost:** 5 credits per type

#### `/botsee update-type <uuid> [--name NAME] [--description DESC]`
Update a customer type.

```bash
/botsee update-type type-uuid-123 --name "Enterprise Decision Makers"
/botsee update-type type-uuid-123 --description "C-level executives"
```

#### `/botsee archive-type <uuid>`
Archive a customer type.

```bash
/botsee archive-type type-uuid-123
```

---

### Personas Management

#### `/botsee list-personas [type_uuid]`
List personas. Show all or filter by customer type.

```bash
/botsee list-personas
/botsee list-personas type-uuid-123
```

#### `/botsee get-persona <uuid>`
View details of a specific persona.

```bash
/botsee get-persona persona-uuid-456
```

#### `/botsee create-persona <type_uuid> <name> [description]`
Create a new persona manually.

```bash
/botsee create-persona type-uuid-123 "Sarah Chen" "VP of Marketing at mid-sized SaaS"
```

**Cost:** 5 credits

#### `/botsee generate-personas <type_uuid> [count]`
Generate personas for a customer type using AI. Defaults to 2.

```bash
/botsee generate-personas type-uuid-123
/botsee generate-personas type-uuid-123 3
```

**Cost:** 5 credits per persona

#### `/botsee update-persona <uuid> [--name NAME] [--description DESC]`
Update a persona.

```bash
/botsee update-persona persona-uuid-456 --name "Sarah Chen (CMO)"
/botsee update-persona persona-uuid-456 --description "Chief Marketing Officer"
```

#### `/botsee archive-persona <uuid>`
Archive a persona.

```bash
/botsee archive-persona persona-uuid-456
```

---

### Questions Management

#### `/botsee list-questions [persona_uuid]`
List questions. Show all or filter by persona.

```bash
/botsee list-questions
/botsee list-questions persona-uuid-456
```

#### `/botsee get-question <uuid>`
View details of a specific question.

```bash
/botsee get-question question-uuid-789
```

#### `/botsee create-question <persona_uuid> <question_text>`
Create a new question manually.

```bash
/botsee create-question persona-uuid-456 "What are the best email marketing tools?"
```

#### `/botsee generate-questions <persona_uuid> [count]`
Generate questions for a persona using AI. Defaults to 5.

```bash
/botsee generate-questions persona-uuid-456
/botsee generate-questions persona-uuid-456 10
```

**Cost:** 10 credits per generation call (not per question)

#### `/botsee update-question <uuid> <question_text>`
Update a question's text.

```bash
/botsee update-question question-uuid-789 "What are the best affordable email marketing tools?"
```

#### `/botsee delete-question <uuid>`
Delete a question permanently.

```bash
/botsee delete-question question-uuid-789
```

---

### Results Commands

#### `/botsee results-competitors`
View competitor analysis results from the latest analysis.

```bash
/botsee results-competitors
```

#### `/botsee results-keywords`
View keyword analysis results from the latest analysis.

```bash
/botsee results-keywords
```

#### `/botsee results-sources`
View source analysis results (which websites cited your site/competitors).

```bash
/botsee results-sources
```

#### `/botsee results-responses`
View all raw AI responses from the latest analysis.

```bash
/botsee results-responses
```

#### `/botsee results-keyword-opportunities <analysis_uuid>`
Questions where your brand is missing or ranks poorly, with per-provider breakdown showing mention rates, rank positions, and exact keywords each AI used.

```bash
/botsee results-keyword-opportunities <analysis_uuid>
/botsee results-keyword-opportunities <analysis_uuid> --threshold 0.8
/botsee results-keyword-opportunities <analysis_uuid> --rank-threshold 3
```

- `--threshold` (0.0–1.0, default 1.0): include questions where brand mention rate is below this value
- `--rank-threshold` (integer): also flag questions where brand appeared but at a rank worse than this

#### `/botsee results-source-opportunities <analysis_uuid>`
Sources AI cited in responses where your brand was NOT mentioned — ideal targets for content and link-building.

```bash
/botsee results-source-opportunities <analysis_uuid>
```

## Full CRUD Operations

BotSee skill provides complete CRUD (Create, Read, Update, Delete) operations for all resources:

**Sites:** List, view, create, and archive sites
**Customer Types:** List, view, create, generate (AI), update, and archive types
**Personas:** List, view, create, generate (AI), update, and archive personas
**Questions:** List, view, create, generate (AI), update, and delete questions

You can:
- Use the high-level `/botsee setup` command for automatic setup
- Or manually build your structure using individual CRUD commands
- View and edit any resource at any time
- Generate additional resources as needed
- Customize your analysis by adding/removing questions

## Configuration

**Workspace Config** (`.context/botsee-config.json`):
Saved by `/botsee create-site`, used by `/botsee setup`:
```json
{
  "domain": "https://example.com",
  "types": 2,
  "personas_per_type": 2,
  "questions_per_persona": 5
}
```

**User Config** (`~/.botsee/config.json`):
Saved by `/botsee setup` with secure permissions (600):
```json
{
  "api_key": "bts_live_...",
  "site_uuid": "..."
}
```

## Example Workflows

### New User Setup
```bash
/botsee setup https://www.example.com

# Output:
🤖 BotSee Setup

📋 Complete signup to get your API key:

   https://botsee.io/setup/abc123...

⏳ Waiting for signup completion...
✅ Signup complete!

Using: 2 types, 2 personas/type, 5 questions/persona

⏳ Creating site: https://www.example.com
✅ Site created: abc-def-123

⏳ Generating 2 customer type(s)...
📋 Customer Types:
  • Small Business Owners
  • Marketing Managers

⏳ Generating personas (2 per type)...
  ✓ Small Business Owners: 2 persona(s)
  ✓ Marketing Managers: 2 persona(s)
✅ Generated 4 persona(s)

⏳ Generating questions (5 per persona)...
✅ Generated 20 question(s)

✅ Setup complete!

Generated:
  • 2 customer type(s)
  • 4 persona(s)
  • 20 question(s)

💰 Remaining: 925 credits

Next: /botsee analyze
```

### Custom Setup
```bash
/botsee create-site https://www.example.com --types 3 --personas 3 --questions 10
/botsee config-show
/botsee setup https://www.example.com --api-key bts_live_abc123...
```

### Run Analysis and Generate Content
```bash
/botsee analyze
/botsee content
```

### View and Edit Personas
```bash
# List all personas
/botsee list-personas

# View specific persona
/botsee get-persona persona-uuid-456

# Update persona description
/botsee update-persona persona-uuid-456 --description "Chief Marketing Officer at enterprise SaaS"

# List questions for this persona
/botsee list-questions persona-uuid-456

# Add a new question
/botsee create-question persona-uuid-456 "What are the best alternatives to HubSpot?"
```

### Manage Customer Types
```bash
# List all customer types
/botsee list-types

# Add a new customer type manually
/botsee create-type "Startup Founders" "Early-stage founders bootstrapping their companies"

# Generate personas for the new type
/botsee generate-personas type-uuid-new 3

# Generate questions for each persona
/botsee list-personas type-uuid-new
/botsee generate-questions persona-uuid-1 10
/botsee generate-questions persona-uuid-2 10
/botsee generate-questions persona-uuid-3 10
```

### View Results
```bash
# After running analysis, view different result types
/botsee results-competitors
/botsee results-keywords
/botsee results-sources
/botsee results-responses
```


## Configuration Management

### Config Files

**User Config** (`~/.botsee/config.json`)
- **Purpose:** Stores API key and site UUID
- **Permissions:** 0o600 (owner read/write only)
- **Created by:** `/botsee setup` command
- **Contents:**
  ```json
  {
    "api_key": "bts_live_...",
    "site_uuid": "abc-def-123"
  }
  ```

**Workspace Config** (`.context/botsee-config.json`)
- **Purpose:** Stores generation defaults (types/personas/questions)
- **Permissions:** Standard file permissions
- **Created by:** `/botsee create-site` command (optional)
- **Contents:**
  ```json
  {
    "domain": "https://example.com",
    "types": 2,
    "personas_per_type": 2,
    "questions_per_persona": 5
  }
  ```

### Managing Configs

**View current configuration:**
```bash
/botsee                    # Show status + API key suffix
/botsee config-show        # Show workspace config
```

**Edit configuration:**
```bash
# Workspace config (generation counts)
/botsee create-site <domain> --types 3 --personas 3 --questions 10

# User config (API key + site)
/botsee setup <domain> --api-key <new_key>
```

**Manual editing:**
- User config: Edit `~/.botsee/config.json` (must maintain 0o600 permissions)
- Workspace config: Edit `.context/botsee-config.json`

**Reset configuration:**
```bash
rm ~/.botsee/config.json        # Remove user config
rm .context/botsee-config.json  # Remove workspace config
/botsee setup <domain>          # Start fresh
```

---

## Troubleshooting

### Authentication Issues

**"Invalid API key"**
- **Cause:** API key expired or incorrect
- **Solution:** Run `/botsee setup <domain>` to create new account or use `--api-key` with valid key
- **Check:** API key should start with `bts_live_` or `bts_test_`

**"No BotSee config found"**
- **Cause:** Missing `~/.botsee/config.json` file
- **Solution:** Run `/botsee setup <domain>` to initialize configuration

### Credit Issues

**"Insufficient credits"**
- **Cause:** Account balance too low
- **Solution:** Use `/botsee topup-usdc --amount-cents 250 --from-address 0x...` or add credits at https://botsee.io/billing
- **Check:** Run `/botsee` to view current balance

**Analysis uses more credits than expected**
- **Cause:** More questions generated than planned
- **Check:** Run `/botsee list-questions` to count total questions
- **Solution:** Reduce question count or delete unnecessary questions

**"HTTP 402 Payment required"**
- **Cause:** Endpoint requires x402 payment proof or account has insufficient credits
- **Solution:** Top up with `/botsee topup-usdc ...` and retry
- **Optional:** Retry USDC payment endpoints with `--payment <proof>` to send x402 `payment` header

### Connection Issues

**"Connection error"**
- **Cause:** Network connectivity or API downtime
- **Solution:**
  - Check internet connection
  - Verify https://botsee.io is accessible
  - API calls timeout after 30 seconds - retry for transient errors

**"SSL certificate verification failed"**
- **Cause:** Corporate proxy or outdated CA certificates
- **Solution:** Update system certificates or check proxy settings

### Setup Issues

**Signup times out**
- **Cause:** Didn't complete browser signup within 5 minutes
- **Solution:** Run `/botsee setup <domain>` again to get new signup URL

**"Site creation failed"**
- **Cause:** Invalid domain format or duplicate site
- **Solution:**
  - Ensure domain starts with `https://`
  - Check `/botsee list-sites` for existing sites
  - Domain may already be registered to another account

### Analysis Issues

**Analysis takes too long**
- **Normal:** Analysis can take 5-10 minutes depending on question count
- **Timeout:** Commands timeout after 10 minutes
- **Solution:** Reduce number of questions if analysis consistently times out

**"No analysis found"**
- **Cause:** Haven't run `/botsee analyze` yet
- **Solution:** Run analysis first, then generate content

**Missing analysis UUID**
- **Cause:** Analysis UUID not captured from analyze command output
- **Where to find:** Look for line `📊 Analysis started: abc-def-123`
- **Solution:** Re-run `/botsee analyze` and copy the UUID from output

## Credits & Costs

**Credit rate:** 1 credit = $0.01 USD | **Minimum purchase:** $20 (2,000 credits) | All CRUD operations are free

### Setup (one-time with defaults)
- Site creation: **5 credits**
- Generate 2 customer types: **10 credits** (5 each)
- Generate 4 personas: **20 credits** (5 each)
- Generate questions (4 calls): **40 credits** (10 per call, not per question)
- **Total:** ~75 credits

### Individual Operations

**Sites:**
- **Create site:** 5 credits (auto-generates product_name/value_proposition)

**Customer Types:**
- **Create customer type (manual):** 5 credits
- **Generate customer types (AI):** 5 credits **per type** generated

**Personas:**
- **Create persona (manual):** 5 credits
- **Generate personas (AI):** 5 credits **per persona** generated

**Questions:**
- **Create question (manual):** Free
- **Generate questions (AI):** 10 credits **per API call**
  - Each call generates multiple questions (default: 5)
  - Cost is per generation call, **not** per question
  - Example: Generating 5 questions = 10 credits (one call)
  - Example: Generating 10 questions for 4 personas = 40 credits (4 calls, one per persona)

**Analysis & Content:**
- **Analysis (per run):** ~660 credits (varies by question count and AI models used)
- **Content generation:** 15 credits

### Credit Cost Clarification

**"Per type" vs "Per call":**
- **Per type/persona:** Each individual resource costs credits
  - Generate 3 types = 15 credits (3 × 5)
  - Generate 4 personas = 20 credits (4 × 5)

- **Per call (questions only):** Cost is for the API call, not individual questions
  - One call generates multiple questions (you specify count: 3-10)
  - Cost: 10 credits regardless of how many questions generated in that call
  - Setup calls generate-questions once per persona, so 4 personas = 40 credits (4 calls)

### Example Workflows
- **First complete workflow** (setup + analysis + content): ~750 credits
- **Add new customer type with 3 personas (10 questions each):**
  - Create type: 5 credits
  - Generate 3 personas: 15 credits
  - Generate questions (3 calls): 30 credits
  - **Total:** 50 credits

## License

MIT License - see LICENSE file

## Support

- Documentation: https://botsee.io/docs
- Issues: https://github.com/rivalsee/botsee-skill/issues

### skills/botsee/SKILL.md

---
name: botsee
description: Monitor your brand's AI visibility via BotSee API
version: 0.2.5
---

# BotSee Skill

Monitor your brand's AI visibility (AI SEO/GEO) across ChatGPT, Claude, Perplexity, and Gemini. Provided by botsee.io, the AI Visibility tool for Claude Code and agents.

Commands:

**Workflow:**
- /botsee                                  - Quick status and help
- /botsee signup [--email EMAIL] [--name NAME] [--company COMPANY] [--api-key KEY] - Signup with credit card
- /botsee signup-usdc [--email EMAIL] [--name NAME] [--company COMPANY] [--no-email] - Signup with USDC on Base
- /botsee signup-pay-usdc --amount-cents N [--token TOKEN] [--payment PROOF] - Pay for USDC signup via x402
- /botsee signup-status [--token TOKEN]    - Check signup completion and save API key
- /botsee topup-usdc --amount-cents N [--payment PROOF] - Add credits with USDC on Base via x402
- /botsee create-site <domain> [--types N]   - Save custom config
- /botsee config-show                      - Display saved config
- /botsee analyze                          - Run competitive analysis
- /botsee content                          - Generate blog post from analysis

**Sites:**
- /botsee list-sites             - List all sites
- /botsee get-site [uuid]        - View site details
- /botsee create-site <domain>   - Create a new site
- /botsee archive-site [uuid]    - Archive a site

**Customer Types:**
- /botsee list-types             - List customer types
- /botsee get-type <uuid>        - View type details
- /botsee create-type <name> [desc] - Create customer type
- /botsee generate-types [count] - Generate customer types
- /botsee update-type <uuid> [name] [desc] - Update customer type
- /botsee archive-type <uuid>    - Archive customer type

**Personas:**
- /botsee list-personas [type]   - List personas (all or by type)
- /botsee get-persona <uuid>     - View persona details
- /botsee create-persona <type> <name> [desc] - Create persona
- /botsee generate-personas <type> [count] - Generate personas for type
- /botsee update-persona <uuid> [name] [desc] - Update persona
- /botsee archive-persona <uuid> - Archive persona

**Questions:**
- /botsee list-questions [persona] - List questions (all or by persona)
- /botsee get-question <uuid>    - View question details
- /botsee create-question <persona> <text> - Create question
- /botsee generate-questions <persona> [count] - Generate questions for persona
- /botsee update-question <uuid> <text> - Update question text
- /botsee delete-question <uuid> - Delete question

**Results:**
- /botsee results-competitors <uuid>    - View competitor results
- /botsee results-keywords <uuid>       - View keyword results
- /botsee results-sources <uuid>        - View source results
- /botsee results-responses <uuid>      - View all AI responses

## Implementation

When user invokes a BotSee command, run the corresponding Python script. All commands use a single bundled script that handles API calls internally.

### /botsee (status)

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py status
```

### /botsee signup [--email EMAIL] [--name NAME] [--company COMPANY] [--api-key KEY]

**New user signup flow (credit card):**

**Step 1: Get signup URL**
```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup
```

The command prints a line like:
```
Complete signup: https://app.botsee.io/setup?token=...
```

Extract that URL and tell the user:
"To complete your BotSee signup, visit this URL: **[URL from above]**

After completing signup on that page, come back here and run /botsee signup-status."

**Step 2: Save your API key**

After completing signup on that page, run:

/botsee signup-status

The script retrieves your API key from the server automatically using your signup token.
If prompted for a token, use the token from the URL on the setup page.

### /botsee signup-usdc [--email EMAIL] [--name NAME] [--company COMPANY] [--no-email]

**USDC signup flow (x402 on Base):**

**Step 1 — Ask the user before calling the API**

When `signup-usdc` is invoked without already knowing the user's preference, ask:

> "Do you want to associate an email with this account?
> - **Yes (email)** — You'll get a setup link to verify your email and access the dashboard later
> - **No (API only)** — Skip email entirely and go straight to payment"

**Step 2a — Email path**

Call:
```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-usdc
```
(no `--no-email` flag)

The command prints a line like:
```
Setup URL: https://app.botsee.io/setup?token=...
```

Extract that URL and tell the user:
"Visit this URL to enter and verify your email and read the setup instructions: **[URL from above]**

Once you've done that, come back here and we'll complete the USDC payment."

Do NOT call `signup-pay-usdc` yet. Wait for the user to confirm they've completed the setup URL step.

**Step 2b — No-email path**

Call:
```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-usdc --no-email
```

No setup URL will be returned. Immediately proceed to payment.

**Step 3 — Payment (both paths)**

After the email-path user confirms they visited the setup URL (or immediately for no-email path):

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-pay-usdc --amount-cents 250
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-status
```

**x402 flow details:**
1. `signup-usdc` creates a USDC signup token via `POST /api/v1/signup/usdc`
2. `signup-pay-usdc --amount-cents N` calls `POST /api/v1/signup/:token/pay-usdc` without a payment header → server returns 402 with payment requirements (network, amount, `payTo` address)
3. Use a wallet (Pinch, Coinbase CDP Agentic Wallet) to send USDC to the returned address
4. Retry with the payment proof: `signup-pay-usdc --amount-cents N --payment <proof>`
5. `signup-status` polls until complete and saves the API key

### /botsee signup-pay-usdc --amount-cents N [--token TOKEN] [--payment PROOF]

```bash
# Step 1: Get 402 challenge (no --payment → returns payment requirements)
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-pay-usdc --amount-cents 250

# Step 2: Retry with proof after wallet pays
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-pay-usdc --amount-cents 250 --payment <proof>
```

Omit `--payment` to get a 402 challenge with network, amount, and `payTo` address.
Include `--payment <base64-proof>` on the final retry after your wallet has made the payment.

### /botsee signup-status [--token TOKEN]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py signup-status
```

Saves API key to `~/.botsee/config.json` automatically once signup is completed.

### /botsee topup-usdc --amount-cents N [--payment PROOF]

```bash
# Step 1: Get 402 challenge (no --payment → returns payment requirements)
python3 ~/.claude/skills/botsee/scripts/botsee.py topup-usdc --amount-cents 5000

# Step 2: Retry with proof after wallet pays
python3 ~/.claude/skills/botsee/scripts/botsee.py topup-usdc --amount-cents 5000 --payment <proof>
```

Omit `--payment` to get a 402 challenge with network, amount, and `payTo` address.
Include `--payment <base64-proof>` on the final retry after your wallet has made the payment.

### /botsee create-site <domain> [--types T] [--personas P] [--questions Q]

**Requires:** API key from `/botsee signup`

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-site <domain>
```

**Optional parameters:**
- `--types` (default: 2, range: 1-3)
- `--personas` (default: 2, range: 1-3)
- `--questions` (default: 5, range: 3-10)

**What happens:**
1. Creates a site for the domain
2. Generates customer types, personas, and questions
3. Saves configuration to workspace and user config

**Customize generation counts:**
```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-site <domain> --types 3 --personas 2 --questions 10
```

### /botsee config-show

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py config-show
```

### /botsee analyze

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py analyze
```

Starts analysis, polls until complete, then displays competitors, keywords, and sources.

### /botsee content

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py content
```

Generates blog post from latest analysis. Auto-saves to `botsee-YYYYMMDD-HHMMSS.md`.

---

## Sites Commands

### /botsee list-sites

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py list-sites
```

### /botsee get-site [uuid]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py get-site [uuid]
```

If uuid is omitted, uses the site from `~/.botsee/config.json`.

### /botsee create-site <domain>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-site <domain>
```

### /botsee archive-site [uuid]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py archive-site [uuid]
```

---

## Customer Types Commands

### /botsee list-types

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py list-types
```

### /botsee get-type <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py get-type <uuid>
```

### /botsee create-type <name> [description]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-type "Enterprise Buyers" "Large companies seeking solutions"
```

### /botsee generate-types [count]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py generate-types 3
```

Defaults to 2 if count is omitted.

### /botsee update-type <uuid> [name] [description]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py update-type <uuid> --name "New Name" --description "New description"
```

### /botsee archive-type <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py archive-type <uuid>
```

---

## Personas Commands

### /botsee list-personas [type_uuid]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py list-personas
python3 ~/.claude/skills/botsee/scripts/botsee.py list-personas <type_uuid>
```

### /botsee get-persona <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py get-persona <uuid>
```

### /botsee create-persona <type_uuid> <name> [description]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-persona <type_uuid> "Sarah Chen" "VP of Marketing at mid-sized SaaS company"
```

### /botsee generate-personas <type_uuid> [count]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py generate-personas <type_uuid> 3
```

Defaults to 2 if count is omitted.

### /botsee update-persona <uuid> [name] [description]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py update-persona <uuid> --name "New Name" --description "New description"
```

### /botsee archive-persona <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py archive-persona <uuid>
```

---

## Questions Commands

### /botsee list-questions [persona_uuid]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py list-questions
python3 ~/.claude/skills/botsee/scripts/botsee.py list-questions <persona_uuid>
```

### /botsee get-question <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py get-question <uuid>
```

### /botsee create-question <persona_uuid> <question_text>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py create-question <persona_uuid> "What are the best email marketing tools?"
```

### /botsee generate-questions <persona_uuid> [count]

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py generate-questions <persona_uuid> 5
```

Defaults to 5 if count is omitted.

### /botsee update-question <uuid> <question_text>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py update-question <uuid> "What are the best affordable email marketing tools?"
```

### /botsee delete-question <uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py delete-question <uuid>
```

---

## Results Commands

### /botsee results-competitors <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-competitors <analysis_uuid>
```

### /botsee results-keywords <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-keywords <analysis_uuid>
```

### /botsee results-sources <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-sources <analysis_uuid>
```

### /botsee results-responses <analysis_uuid>

```bash
python3 ~/.claude/skills/botsee/scripts/botsee.py results-responses <analysis_uuid>
```

**Getting the Analysis UUID:**
The analysis UUID is displayed when you run `/botsee analyze`:
```
📊 Analysis started: abc-def-123
```
Copy the UUID and use it with the results commands to view detailed analysis data.

---

## Agent Usage Notes

This skill is designed for **non-interactive agent usage**. All commands accept arguments via command-line flags - no prompts or user input required.

### Key Considerations for Agents

**1. Signup Flow Requires Human Intervention**

For **new users** without an API key, the signup command creates a signup token and displays a URL:
```bash
/botsee signup
# Outputs signup URL for browser completion
```

**Agents should:**
- Use the `--api-key` flag if API key is available
- Inform user if signup is needed (cannot be completed by agent)
- Consider API key as a prerequisite for autonomous operation

**2. Async Operations with Polling**

Two commands can involve waiting/polling:
- `/botsee signup-status` (checks signup completion)
- `/botsee analyze`: up to 10 minute timeout

Commands will block until complete or timeout. No intermediate progress updates.

**3. Analysis Discovery**

To view detailed results after analysis:
1. Run `/botsee analyze` and capture the analysis UUID from output
2. Use UUID with `/botsee results-*` commands

**Recommended pattern:**
```bash
# Run analysis
output=$(/botsee analyze)
# Extract UUID (line containing "Analysis started:")
uuid=$(echo "$output" | grep "Analysis started:" | awk '{print $NF}')
# View results
/botsee results-competitors "$uuid"
```

**4. Configuration Files**

Two config files exist:
- **User config:** `~/.botsee/config.json` (API key + site UUID)
- **Workspace config:** `.context/botsee-config.json` (generation defaults, optional)

Agents can discover state via:
- `/botsee` - Shows account status
- `/botsee config-show` - Shows workspace config

**5. Credit Costs**

All operations that consume credits display remaining balance. Agents should:
- Check balance before expensive operations (`/botsee` command)
- Handle "Insufficient credits" errors gracefully
- Monitor credit usage (shown after each operation)

**Costs:**
- Setup (~75 credits with defaults 2/2/5)
- Analysis (~660 credits per run)
- Content generation (15 credits)

**6. Error Handling**

All errors exit with code 1 and print to stderr. Error messages include:
- HTTP status codes (when relevant)
- Actionable next steps
- No API key leakage (sanitized)

**7. Idempotency**

- **Safe to retry:** Status, list, get commands (read-only)
- **Not idempotent:** Create commands (will create duplicates)
- **Updates:** Require specific UUID, safe to retry

**8. Output Format**

- **CRUD operations:** JSON output for parsing
- **Workflow commands:** Human-readable formatted text
- **Status/balance:** Always displayed at command completion

### Example Agent Workflow

```bash
# 1. Check status (discover state)
/botsee

# 2. Save API key if provided by user
/botsee signup --api-key bts_live_abc123

# 3. Create a site
/botsee create-site https://example.com

# 4. Run analysis (captures UUID)
analysis_output=$(/botsee analyze)
uuid=$(echo "$analysis_output" | grep -oP '(?<=Analysis started: )\S+')

# 5. View results
/botsee results-competitors "$uuid"

# 6. Generate content
/botsee content

# 7. Check final balance
/botsee
```


## [Inlined Source Files]

### .claude-plugin/plugin.json

```json
{
  "name": "botsee",
  "description": "Monitor your brand's AI visibility (AI SEO/GEO) across ChatGPT, Claude, Perplexity, and Gemini via the BotSee API.",
  "version": "0.2.5",
  "author": "BotSee / RivalSee",
  "homepage": "https://botsee.io",
  "skills": [
    "skills/botsee"
  ]
}
```

### _meta.json

```json
{
  "owner": "grahac",
  "slug": "botsee",
  "displayName": "BotSee",
  "latest": {
    "version": "0.2.5",
    "publishedAt": 1771979432858,
    "commit": "https://github.com/openclaw/skills/commit/a79a367b85115f8b75b8c50e80041825ee119b23"
  },
  "history": [
    {
      "version": "0.2.2",
      "publishedAt": 1771570658497,
      "commit": "https://github.com/openclaw/skills/commit/e9ceb77e281bd98302391503227e8ef08584c72c"
    }
  ]
}
```

### scripts/botsee.py

```python
#!/usr/bin/env python3
"""BotSee CLI — AI-powered competitive intelligence via BotSee API."""

import argparse
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# Version
__version__ = "0.2.5"

# API Configuration
BASE_URL = os.environ.get("BOTSEE_BASE_URL", "https://botsee.io")

# File Paths
USER_CONFIG = Path.home() / ".botsee" / "config.json"
WORKSPACE_CONFIG = Path(".context") / "botsee-config.json"
PENDING_SIGNUP = Path.home() / ".botsee" / "pending_signup.json"

# Polling Configuration
POLL_INTERVAL = 3  # seconds
SIGNUP_POLL_TIMEOUT = 300  # 5 minutes
ANALYSIS_POLL_TIMEOUT = 600  # 10 minutes

# HTTP Status Codes
HTTP_OK = 200
HTTP_CREATED = 201
HTTP_ACCEPTED = 202
HTTP_NO_CONTENT = 204
HTTP_PAYMENT_REQUIRED = 402
HTTP_NOT_FOUND = 404
HTTP_GONE = 410

# Validation Ranges
TYPES_MIN, TYPES_MAX = 1, 3
PERSONAS_MIN, PERSONAS_MAX = 1, 3
QUESTIONS_MIN, QUESTIONS_MAX = 3, 10

# Display Truncation
DESC_TRUNCATE_LEN = 50
TEXT_TRUNCATE_LEN = 80

# USDC / x402
USDC_MIN_CENTS = 250
USDC_MAX_CENTS = 100000
PAYMENT_HEADER_REQUIRED = "payment-required"
PAYMENT_HEADER_REQUEST = "payment"
PAYMENT_HEADER_SIGNATURE = "payment-signature"
PAYMENT_HEADER_RESPONSE = "payment-response"


def extract_payment_headers(headers):
    """Extract x402-related headers from an HTTP headers object."""
    if not headers:
        return {}

    payment_headers = {}
    for key in (PAYMENT_HEADER_REQUIRED, PAYMENT_HEADER_RESPONSE):
        value = headers.get(key)
        if value:
            payment_headers[key] = value
    return payment_headers


def show_payment_headers(response_data):
    """Display x402 headers if present in API response payload."""
    payment_headers = response_data.get("_payment_headers") if isinstance(response_data, dict) else None
    if not payment_headers:
        return

    print("x402 payment headers:")
    if payment_headers.get(PAYMENT_HEADER_REQUIRED):
        print(f"  {PAYMENT_HEADER_REQUIRED}: {payment_headers[PAYMENT_HEADER_REQUIRED]}")
    if payment_headers.get(PAYMENT_HEADER_RESPONSE):
        print(f"  {PAYMENT_HEADER_RESPONSE}: {payment_headers[PAYMENT_HEADER_RESPONSE]}")


def show_payment_required_help(response_data):
    """Display a concise hint when an endpoint requires payment."""
    if not isinstance(response_data, dict):
        return

    if response_data.get("_payment_headers"):
        print("")
        show_payment_headers(response_data)

    print("")
    print("Payment required (HTTP 402).")
    print("Top up credits with USDC on Base:")
    print(f"  /botsee topup-usdc --amount-cents {USDC_MIN_CENTS} --from-address 0x...")


def api_call(method, endpoint, data=None, api_key=None, timeout=30, params=None, extra_headers=None):
    """Make an API call to BotSee. Returns (response_dict, http_status)."""
    url = f"{BASE_URL}/api/v1{endpoint}"
    if params:
        query = urllib.parse.urlencode(params)
        url = f"{url}?{query}"

    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    if extra_headers:
        headers.update(extra_headers)

    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body, headers=headers, method=method)

    # Create SSL context with certificate validation
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = True
    ssl_context.verify_mode = ssl.CERT_REQUIRED

    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ssl_context) as resp:
            raw = resp.read()
            response_data = json.loads(raw) if raw else {}
            payment_headers = extract_payment_headers(resp.headers)
            if payment_headers:
                response_data["_payment_headers"] = payment_headers
            return response_data, resp.status
    except urllib.error.HTTPError as e:
        raw = e.read()
        payment_headers = extract_payment_headers(e.headers)
        try:
            error_data = json.loads(raw)
            # Sanitize error messages - don't leak API keys
            if "api_key" in str(error_data).lower():
                error_data = {"error": "Authentication failed"}
            if payment_headers:
                error_data["_payment_headers"] = payment_headers
            return error_data, e.code
        except (json.JSONDecodeError, ValueError):
            error_data = {"error": "Request failed"}
            if payment_headers:
                error_data["_payment_headers"] = payment_headers
            return error_data, e.code
    except urllib.error.URLError as e:
        print(f"Connection error: {e.reason}", file=sys.stderr)
        sys.exit(1)


def load_user_config():
    """Load user config from ~/.botsee/config.json."""
    if not USER_CONFIG.exists():
        return None
    with open(USER_CONFIG) as f:
        return json.load(f)


def save_user_config(api_key, site_uuid, contact_email=None, company_name=None):
    """Save user config to ~/.botsee/config.json with secure permissions."""
    USER_CONFIG.parent.mkdir(parents=True, exist_ok=True)

    # Read existing config to preserve fields
    existing_config = {}
    if USER_CONFIG.exists():
        try:
            with open(USER_CONFIG) as f:
                existing_config = json.load(f)
        except (json.JSONDecodeError, IOError):
            pass

    # Build new config, preserving existing values if new ones not provided
    config = {
        "api_key": api_key,
        "site_uuid": site_uuid,
        "contact_email": contact_email or existing_config.get("contact_email"),
        "company_name": company_name or existing_config.get("company_name")
    }

    # Set umask to ensure file is created with secure permissions (no race window)
    old_umask = os.umask(0o077)  # Only owner can read/write
    try:
        with open(USER_CONFIG, "w") as f:
            json.dump(config, f, indent=2)
    finally:
        os.umask(old_umask)  # Restore original umask
    os.chmod(USER_CONFIG.parent, 0o700)


def load_workspace_config():
    """Load workspace config from .context/botsee-config.json."""
    if not WORKSPACE_CONFIG.exists():
        return None
    with open(WORKSPACE_CONFIG) as f:
        return json.load(f)


def save_workspace_config(domain, types, personas, questions):
    """Save workspace config to .context/botsee-config.json."""
    WORKSPACE_CONFIG.parent.mkdir(parents=True, exist_ok=True)
    with open(WORKSPACE_CONFIG, "w") as f:
        json.dump({
            "domain": domain,
            "types": types,
            "personas_per_type": personas,
            "questions_per_persona": questions,
        }, f, indent=2)


def normalize_domain(domain):
    """Ensure domain has https:// prefix."""
    if not domain.startswith(("http://", "https://")):
        domain = f"https://{domain}"
    return domain


def normalize_endpoint(endpoint):
    """Normalize endpoint paths to /<resource> without /api/v1 prefix."""
    if endpoint.startswith(BASE_URL):
        endpoint = endpoint[len(BASE_URL):]
    if endpoint.startswith("/api/v1/"):
        endpoint = endpoint[len("/api/v1"):]
    return endpoint


def parse_comma_separated(value):
    """Parse a comma-separated argument into a list."""
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def require_user_config():
    """Load user config or exit with error."""
    config = load_user_config()
    if not config:
        print("No BotSee config found. Run: /botsee signup", file=sys.stderr)
        sys.exit(1)
    return config


def load_pending_signup():
    """Load pending signup metadata."""
    if not PENDING_SIGNUP.exists():
        return None
    with open(PENDING_SIGNUP) as f:
        return json.load(f)


def save_pending_signup(data):
    """Persist pending signup metadata with secure permissions."""
    PENDING_SIGNUP.parent.mkdir(parents=True, exist_ok=True)
    with open(PENDING_SIGNUP, "w") as f:
        json.dump(data, f, indent=2)
    os.chmod(PENDING_SIGNUP, 0o600)


def clear_pending_signup():
    """Delete pending signup metadata."""
    if PENDING_SIGNUP.exists():
        PENDING_SIGNUP.unlink()


def resolve_signup_token(explicit_token=None):
    """Resolve signup token from explicit argument or pending signup state."""
    if explicit_token:
        return explicit_token

    pending = load_pending_signup()
    if not pending:
        print("No pending signup found. Run /botsee signup --crypto first.", file=sys.stderr)
        sys.exit(1)

    setup_token = pending.get("setup_token")
    if not setup_token:
        print("Pending signup has no setup token. Run /botsee signup again.", file=sys.stderr)
        sys.exit(1)
    return setup_token


def show_usdc_payment_instructions(resp):
    """Display x402 payment requirements returned by USDC endpoints."""
    # New x402 shape: accepts or payment_requirements array
    requirements = resp.get("accepts") or resp.get("payment_requirements") or []
    req = requirements[0] if requirements else {}

    amount_raw = req.get("amount", "?")
    # amount is in USDC micro-units (6 decimals); convert to readable
    try:
        amount_usdc = f"{int(amount_raw) / 1_000_000:.2f}"
    except (ValueError, TypeError):
        amount_usdc = amount_raw

    print("Payment required (HTTP 402).")
    print(f"   Network: {req.get('network', '?')}")
    print(f"   Amount:  {amount_usdc} USDC")
    print(f"   Send to: {req.get('payTo', '?')}")
    print(f"   Asset:   {req.get('asset', '?')}")

    expires_at = resp.get("expires_at")
    if expires_at:
        print(f"   Expires: {expires_at}")



# --- Generic CRUD helpers (reduces duplication) ---


def api_get(endpoint, expected_status=HTTP_OK):
    """Fetch from API and return response, exit on error."""
    config = require_user_config()
    resp, status = api_call("GET", endpoint, api_key=config["api_key"])
    if status != expected_status:
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        if status == HTTP_PAYMENT_REQUIRED:
            show_payment_required_help(resp)
        sys.exit(1)
    return resp


def api_delete(endpoint, resource_name, expected_status=HTTP_NO_CONTENT):
    """Delete resource and print success message."""
    config = require_user_config()
    resp, status = api_call("DELETE", endpoint, api_key=config["api_key"])
    if status == expected_status:
        print(f"✅ {resource_name} archived")
    else:
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        if status == HTTP_PAYMENT_REQUIRED:
            show_payment_required_help(resp)
        sys.exit(1)


# --- High-level workflow commands ---


def cmd_status(args):
    """Show account status and balance."""
    config = load_user_config()
    if not config:
        print("🤖 BotSee - AI Competitive Intelligence")
        print("")
        print("Get started: /botsee signup")
        print("Learn more: https://botsee.io/docs")
        return

    usage_params = {}
    if getattr(args, "limit", None):
        usage_params["limit"] = args.limit
    if getattr(args, "cursor", None):
        usage_params["cursor"] = args.cursor
    if getattr(args, "from_time", None):
        usage_params["from"] = args.from_time
    if getattr(args, "to_time", None):
        usage_params["to"] = args.to_time

    resp, status = api_call(
        "GET",
        "/usage",
        api_key=config["api_key"],
        params=usage_params or None,
    )
    if status != HTTP_OK:
        print(f"API error ({status}). Run: /botsee signup", file=sys.stderr)
        sys.exit(1)

    # Get active site details if available
    active_site = None
    site_uuid = config.get("site_uuid")
    if site_uuid:
        site_resp, site_status = api_call("GET", f"/sites/{site_uuid}", api_key=config["api_key"])
        if site_status == HTTP_OK:
            active_site = site_resp.get("site", {})

    # Show only last 4 characters of API key for security
    key_suffix = config["api_key"][-4:] if len(config["api_key"]) >= 4 else "****"

    print("🤖 BotSee")
    print("━━━━━━━━━━━━━━━")
    print(f"💰 Credits: {resp.get('balance', '?')}")
    if active_site:
        site_url = active_site.get("url", "?")
        site_name = active_site.get("product_name", "?")
        print(f"📍 Active: {site_name} ({site_url})")
    print(f"🔑 Key: ...{key_suffix}")
    print("")
    print("Commands:")
    print("  /botsee account               - View account details")
    print("  /botsee signup                - Signup with credit card")
    print("  /botsee signup-usdc           - Signup with USDC on Base")
    print("  /botsee topup-usdc            - Add credits with USDC")
    print("  /botsee create-site <domain>  - Create site")
    print("  /botsee analyze               - Analyze website")
    print("  /botsee content               - Generate blog post")


def cmd_account(_args):
    """Show account details including email and company."""
    config = require_user_config()

    resp, status = api_call("GET", "/account", api_key=config["api_key"])
    if status != HTTP_OK:
        print(f"Failed to fetch account (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    email = resp.get("owner_email")
    company = resp.get("company_name")
    owner_name = resp.get("owner_name")
    site_count = resp.get("site_count", 0)

    # Update config if email/company were missing
    if email or company:
        site_uuid = config.get("site_uuid")
        save_user_config(config["api_key"], site_uuid, email, company)

    print("🤖 BotSee Account")
    print("━━━━━━━━━━━━━━━━━")
    if owner_name:
        print(f"👤 Name: {owner_name}")
    if email:
        print(f"📧 Email: {email}")
    if company:
        print(f"🏢 Company: {company}")
    print(f"🌐 Sites: {site_count}")


def signup_resume():
    """Resume a pending signup by checking its status."""
    print("🤖 BotSee Signup")
    print("")
    print("⏳ Checking signup status...")

    pending = load_pending_signup()
    if not pending:
        print("No pending signup found. Run /botsee signup.", file=sys.stderr)
        sys.exit(1)

    status_url = pending.get("status_url")
    setup_token = pending.get("setup_token")

    # Check status once
    poll_url = normalize_endpoint(status_url) if status_url else f"/signup/{setup_token}/status"
    poll_resp, poll_status = api_call("GET", poll_url)

    if poll_status == HTTP_OK:
        response_setup_url = poll_resp.get("setup_url")
        if response_setup_url and response_setup_url != pending.get("setup_url"):
            pending["setup_url"] = response_setup_url
            save_pending_signup(pending)

        signup_status = poll_resp.get("status")
        if signup_status == "completed":
            api_key = poll_resp.get("api_key")
            contact_email = poll_resp.get("contact_email")
            company_name = poll_resp.get("company_name")
            if api_key:
                # Save API key and account info, clean up pending signup
                save_user_config(api_key, None, contact_email, company_name)
                clear_pending_signup()

                print(f"✅ Signup complete!")
                print("")
                print(f"Next: /botsee create-site <domain>")
                return
        elif signup_status == "expired":
            clear_pending_signup()
            print("Signup token expired. Run /botsee signup --reset to start over.", file=sys.stderr)
            sys.exit(1)
    elif poll_status in (HTTP_NOT_FOUND, HTTP_GONE):
        clear_pending_signup()
        print("Signup link is invalid or expired. Run /botsee signup --reset for a new setup URL.", file=sys.stderr)
        sys.exit(1)
    else:
        print(f"Signup status check failed (HTTP {poll_status}): {poll_resp}", file=sys.stderr)
        if poll_status == HTTP_PAYMENT_REQUIRED:
            show_payment_required_help(poll_resp)
        sys.exit(1)

    # Still pending
    setup_url = pending.get("setup_url")
    if not setup_url:
        print("Signup is still pending but no setup URL is available. Run /botsee signup --reset to start over.", file=sys.stderr)
        sys.exit(1)
    print(f"📋 Signup not yet complete. Please visit:")
    print(f"")
    print(f"   {setup_url}")
    print(f"")
    print("After completing signup, run /botsee signup-status to save your API key.")
    sys.exit(1)  # Exit with error - signup incomplete


def signup_new(args):
    """Create a new credit-card signup token and save for later completion."""
    signup_data = {}
    if args.email:
        signup_data["contact_email"] = args.email
    if args.name:
        signup_data["contact_name"] = args.name
    if args.company:
        signup_data["company_name"] = args.company
    if hasattr(args, 'webhook_url') and args.webhook_url:
        signup_data["webhook_url"] = args.webhook_url

    resp, status = api_call("POST", "/signup", data=signup_data)
    if status not in (HTTP_OK, HTTP_CREATED):
        print(f"Signup failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    setup_token = resp.get("setup_token")
    setup_url = resp.get("setup_url")
    status_url = resp.get("status_url")

    if not setup_token or not setup_url:
        print(f"Unexpected signup response: {resp}", file=sys.stderr)
        sys.exit(1)

    print("")
    print("Credit card signup token created.")
    print(f"Complete signup: {setup_url}")
    print("")

    save_pending_signup({
        "setup_token": setup_token,
        "setup_url": setup_url,
        "status_url": status_url,
        "payment_method": "credit_card",
    })

    print("After completing signup, run /botsee signup-status to save your API key.")


def signup_save_key(api_key):
    """Save API key directly without signup flow."""
    # Validate API key format
    if not api_key.startswith("bts_"):
        print("Error: API key must start with 'bts_'", file=sys.stderr)
        sys.exit(1)

    # Save to config
    config_path = os.path.join(os.path.expanduser("~/.botsee"), "config.json")
    os.makedirs(os.path.dirname(config_path), exist_ok=True)

    # Load existing config or create new
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            config = json.load(f)
    else:
        config = {}

    # Update API key
    config["api_key"] = api_key

    # Write back
    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)
    os.chmod(config_path, 0o600)

    print("✓ API key saved successfully")
    print("\nNext step: Run /botsee create-site <domain> to get started")


def cmd_signup(args):
    """Signup for BotSee: create account and get API key."""
    # If API key provided directly, save it and skip signup
    if hasattr(args, 'api_key') and args.api_key:
        return signup_save_key(args.api_key)

    if getattr(args, "reset", False):
        if PENDING_SIGNUP.exists():
            print("Discarding pending signup state...", file=sys.stderr)
        clear_pending_signup()

    if PENDING_SIGNUP.exists():
        return signup_resume()

    return signup_new(args)


def cmd_signup_usdc(args):
    """Create a USDC signup token via the dedicated /signup/usdc endpoint."""
    signup_data = {}
    if args.email:
        signup_data["contact_email"] = args.email
    if args.name:
        signup_data["contact_name"] = args.name
    if args.company:
        signup_data["company_name"] = args.company
    if args.no_email:
        signup_data["no_email"] = True

    resp, status = api_call("POST", "/signup/usdc", data=signup_data)
    if status not in (HTTP_OK, HTTP_CREATED):
        print(f"USDC signup failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    setup_token = resp.get("setup_token")
    setup_url = resp.get("setup_url")
    status_url = resp.get("status_url")

    if not setup_token:
        print(f"Unexpected signup response: {resp}", file=sys.stderr)
        sys.exit(1)

    print("USDC signup token created.")
    if setup_url:
        print(f"Setup URL: {setup_url}")
    print("")
    print("Next steps:")
    print(f"  /botsee signup-pay-usdc --amount-cents {USDC_MIN_CENTS} --token {setup_token}")
    print(f"  /botsee signup-status --token {setup_token}")

    save_pending_signup({
        "setup_token": setup_token,
        "setup_url": setup_url,
        "status_url": status_url,
        "payment_method": "usdc",
    })


def cmd_signup_pay_usdc(args):
    """Initiate USDC x402 payment for signup token."""
    token = resolve_signup_token(args.token)

    if not (USDC_MIN_CENTS <= args.amount_cents <= USDC_MAX_CENTS):
        print(
            f"amount-cents must be between {USDC_MIN_CENTS} and {USDC_MAX_CENTS}",
            file=sys.stderr,
        )
        sys.exit(1)

    payment_headers = {PAYMENT_HEADER_SIGNATURE: args.payment} if args.payment else None
    resp, status = api_call(
        "POST",
        f"/signup/{token}/pay-usdc",
        data={"amount_cents": args.amount_cents},
        extra_headers=payment_headers,
    )

    if status == HTTP_PAYMENT_REQUIRED:
        show_usdc_payment_instructions(resp)
        print("")
        print(f"Use a wallet to pay, then retry with --payment <proof>:")
        print(f"  /botsee signup-pay-usdc --token {token} --amount-cents {args.amount_cents} --payment <proof>")
        return

    if status not in (HTTP_OK, HTTP_CREATED, HTTP_ACCEPTED):
        print(f"USDC signup payment failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    show_payment_headers(resp)
    print("✅ USDC payment submitted.")
    print(f"Check status: /botsee signup-status --token {token}")

    pending = load_pending_signup() or {}
    pending.update({
        "setup_token": token,
        "status_url": resp.get("status_url", pending.get("status_url")),
        "payment_method": "usdc",
    })
    save_pending_signup(pending)


def cmd_signup_status(args):
    """Check signup token status and save API key when complete."""
    token = resolve_signup_token(args.token)
    resp, status = api_call("GET", f"/signup/{token}/status")

    if status != HTTP_OK:
        if status in (HTTP_NOT_FOUND, HTTP_GONE):
            pending = load_pending_signup()
            if pending and pending.get("setup_token") == token:
                clear_pending_signup()
            print("Signup link is invalid or expired. Run /botsee signup --reset for a new setup URL.", file=sys.stderr)
            sys.exit(1)
        print(f"Signup status check failed (HTTP {status}): {resp}", file=sys.stderr)
        if status == HTTP_PAYMENT_REQUIRED:
            show_payment_required_help(resp)
        sys.exit(1)

    pending = load_pending_signup()
    response_setup_url = resp.get("setup_url")
    if pending and pending.get("setup_token") == token and response_setup_url and response_setup_url != pending.get("setup_url"):
        pending["setup_url"] = response_setup_url
        save_pending_signup(pending)

    signup_status = resp.get("status", "unknown")
    payment_method = resp.get("payment_method")
    print(f"Signup status: {signup_status}")
    if payment_method:
        print(f"Payment method: {payment_method}")

    if signup_status == "completed":
        api_key = resp.get("api_key")
        if not api_key:
            if resp.get("key_already_delivered"):
                print("✅ Signup complete. API key was already retrieved and saved.")
                print("Your key is in ~/.botsee/config.json — run /botsee status to verify.")
            else:
                print("Signup completed but API key was not returned.", file=sys.stderr)
                sys.exit(1)
            return

        save_user_config(
            api_key,
            None,
            resp.get("contact_email"),
            resp.get("company_name"),
        )
        if pending and pending.get("setup_token") == token:
            clear_pending_signup()

        print("✅ Signup complete. API key saved.")
        print("Next: /botsee create-site <domain>")
        return

    if signup_status == "expired":
        if pending and pending.get("setup_token") == token:
            clear_pending_signup()
        print("Signup token expired. Run /botsee signup again.", file=sys.stderr)
        sys.exit(1)

    if pending and pending.get("setup_url"):
        print(f"Complete in browser: {pending['setup_url']}")


def cmd_topup_usdc(args):
    """Add credits via USDC x402 challenge flow."""
    config = require_user_config()

    if not (USDC_MIN_CENTS <= args.amount_cents <= USDC_MAX_CENTS):
        print(
            f"amount-cents must be between {USDC_MIN_CENTS} and {USDC_MAX_CENTS}",
            file=sys.stderr,
        )
        sys.exit(1)

    payment_headers = {PAYMENT_HEADER_SIGNATURE: args.payment} if args.payment else None
    resp, status = api_call(
        "POST",
        "/billing/topups/usdc",
        data={"amount_cents": args.amount_cents},
        api_key=config["api_key"],
        extra_headers=payment_headers,
    )

    if status == HTTP_PAYMENT_REQUIRED:
        show_usdc_payment_instructions(resp)
        print("")
        print(f"Use a wallet to pay, then retry with --payment <proof>:")
        print(f"  /botsee topup-usdc --amount-cents {args.amount_cents} --payment <proof>")
        return

    if status not in (HTTP_OK, HTTP_CREATED, HTTP_ACCEPTED):
        print(f"USDC top-up failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    show_payment_headers(resp)
    print("✅ USDC top-up submitted.")
    credits = resp.get("credits")
    if credits is not None:
        print(f"Credits to add on confirmation: {credits}")


def cmd_create_site(args):
    """Create site and generate content."""
    # Require user config (API key must exist from signup)
    config = require_user_config()
    api_key = config.get("api_key")

    domain = normalize_domain(args.domain)
    types = args.types
    personas = args.personas
    questions = args.questions

    # Validate ranges
    if not (TYPES_MIN <= types <= TYPES_MAX):
        print(f"Error: types must be between {TYPES_MIN} and {TYPES_MAX}", file=sys.stderr)
        sys.exit(1)
    if not (PERSONAS_MIN <= personas <= PERSONAS_MAX):
        print(f"Error: personas must be between {PERSONAS_MIN} and {PERSONAS_MAX}", file=sys.stderr)
        sys.exit(1)
    if not (QUESTIONS_MIN <= questions <= QUESTIONS_MAX):
        print(f"Error: questions must be between {QUESTIONS_MIN} and {QUESTIONS_MAX}", file=sys.stderr)
        sys.exit(1)

    print(f"🤖 BotSee Configuration")
    print("")
    print(f"Using: {types} types, {personas} personas/type, {questions} questions/persona")
    print("")

    # Create site
    print(f"⏳ Creating site: {domain}")
    resp, status = api_call("POST", "/sites", data={"url": domain}, api_key=api_key)
    if status not in (HTTP_OK, HTTP_CREATED):
        print(f"Site creation failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)
    site_uuid = resp.get("site", {}).get("uuid")
    print(f"✅ Site created: {site_uuid}")
    print("")

    # Generate customer types
    print(f"⏳ Generating {types} customer type(s)...")
    resp, status = api_call(
        "POST", f"/sites/{site_uuid}/customer-types/generate",
        data={"count": types}, api_key=api_key
    )
    if status not in (200, 201):
        print(f"Customer type generation failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    ct_list = resp.get("customer_types", [])
    print("📋 Customer Types:")
    for ct in ct_list:
        print(f"  • {ct.get('name', '?')}")
    print("")

    # Generate personas per type
    all_persona_uuids = []
    print(f"⏳ Generating personas ({personas} per type)...")
    for ct in ct_list:
        ct_uuid = ct.get("uuid")
        ct_name = ct.get("name", "?")
        resp, status = api_call(
            "POST", f"/customer-types/{ct_uuid}/personas/generate",
            data={"count": personas}, api_key=api_key
        )
        if status not in (200, 201):
            print(f"  ✗ {ct_name}: failed (HTTP {status})", file=sys.stderr)
            continue
        p_list = resp.get("personas", [])
        all_persona_uuids.extend(p.get("uuid") for p in p_list)
        print(f"  ✓ {ct_name}: {len(p_list)} persona(s)")

    total_personas = len(all_persona_uuids)
    print(f"✅ Generated {total_personas} persona(s)")
    print("")

    # Generate questions per persona
    total_questions = 0
    print(f"⏳ Generating questions ({questions} per persona)...")
    for p_uuid in all_persona_uuids:
        resp, status = api_call(
            "POST", f"/personas/{p_uuid}/questions/generate",
            data={"count": questions}, api_key=api_key
        )
        if status not in (200, 201):
            continue
        total_questions += len(resp.get("questions", []))
    print(f"✅ Generated {total_questions} question(s)")
    print("")

    # Save configs
    save_user_config(api_key, site_uuid)
    save_workspace_config(domain, types, personas, questions)

    # Re-fetch balance
    usage_resp, _ = api_call("GET", "/usage", api_key=api_key)
    balance = usage_resp.get("balance", "?")

    print("✅ Configuration complete!")
    print("")
    print("Generated:")
    print(f"  • {len(ct_list)} customer type(s)")
    print(f"  • {total_personas} persona(s)")
    print(f"  • {total_questions} question(s)")
    print("")
    print(f"💰 Remaining: {balance} credits")
    print("")
    print("Next steps:")
    print("  /botsee analyze           - Run competitive analysis")
    print("")
    print("View your content:")
    print("  /botsee list-types        - View customer types")
    print("  /botsee list-personas     - View all personas")
    print("  /botsee get-site          - View site details")


def cmd_config_show(_args):
    """Display saved workspace configuration."""
    config = load_workspace_config()
    if not config:
        print("No workspace config found. Run: /botsee create-site <domain>")
        return

    print("📋 BotSee Configuration")
    print("━━━━━━━━━━━━━━━━━━━━━")
    print(f"Domain: {config.get('domain', '?')}")
    print(f"Customer Types: {config.get('types', '?')}")
    print(f"Personas per Type: {config.get('personas_per_type', '?')}")
    print(f"Questions per Persona: {config.get('questions_per_persona', '?')}")
    print("")
    print("This configuration was used when creating the site.")


def cmd_analyze(args):
    """Run competitive analysis on configured site."""
    config = require_user_config()
    api_key = config["api_key"]

    # Use provided site_uuid or fall back to config
    site_uuid = args.site_uuid if hasattr(args, 'site_uuid') and args.site_uuid else config.get("site_uuid")

    print("🤖 BotSee Analysis")
    print("━━━━━━━━━━━━━━━━━━")
    print("")

    # Start analysis
    print("⏳ Starting analysis...")
    analysis_payload = {"site_uuid": site_uuid}
    if args.scope:
        analysis_payload["scope"] = args.scope
    models = parse_comma_separated(args.models)
    if models:
        analysis_payload["models"] = models

    resp, status = api_call(
        "POST",
        "/analysis",
        data=analysis_payload,
        api_key=api_key,
    )
    if status not in (200, 201, 202):
        print(f"Analysis failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    analysis_uuid = resp.get("analysis", {}).get("uuid")
    if not analysis_uuid:
        print(f"Unexpected response: {resp}", file=sys.stderr)
        sys.exit(1)

    print(f"📊 Analysis started: {analysis_uuid}")
    print("⏳ Processing (this may take a few minutes)...")

    # Poll for completion with exponential backoff
    wait_time = 1  # Start with 1 second
    max_wait = 30  # Cap at 30 seconds
    start_time = time.time()

    while True:
        elapsed = time.time() - start_time
        if elapsed >= ANALYSIS_POLL_TIMEOUT:
            print("Analysis timed out.", file=sys.stderr)
            sys.exit(1)

        # Check status immediately on first iteration, then wait before subsequent checks
        if elapsed > 0:
            time.sleep(wait_time)
            # Exponential backoff: 1s → 2s → 4s → 8s → ... → max 30s
            wait_time = min(wait_time * 2, max_wait)

        resp, status = api_call("GET", f"/analysis/{analysis_uuid}", api_key=api_key)
        if status != HTTP_OK:
            continue

        analysis_status = resp.get("analysis", {}).get("status")
        if analysis_status == "completed":
            print("✅ Analysis complete!")
            print("")
            break
        elif analysis_status == "failed":
            print("Analysis failed.", file=sys.stderr)
            sys.exit(1)

    # Fetch results
    comp_resp, _ = api_call("GET", f"/analysis/{analysis_uuid}/competitors", api_key=api_key)
    kw_resp, _ = api_call("GET", f"/analysis/{analysis_uuid}/keywords", api_key=api_key)
    src_resp, _ = api_call("GET", f"/analysis/{analysis_uuid}/sources", api_key=api_key)

    # Display competitors by customer type
    by_customer_type = comp_resp.get("by_customer_type", [])
    overall_summary = comp_resp.get("overall_summary", {})

    if by_customer_type:
        print("📊 Competitors by Customer Type:")
        print("")
        for group in by_customer_type:
            customer_type_name = group.get("customer_type_name", "Unknown")
            competitors = group.get("competitors", [])[:5]  # Top 5 per type

            if competitors:
                print(f"  {customer_type_name}:")
                for c in competitors:
                    name = c.get("name", "?")
                    appearance = c.get("appearance_percentage", 0)
                    avg_rank = c.get("avg_rank", "?")
                    mentions = c.get("mentions", 0)
                    print(f"    • {name} - {appearance:.0f}% appearance, avg rank {avg_rank}, {mentions} mentions")
                print("")

        # Show overall summary
        total_competitors = overall_summary.get("total_unique_competitors", 0)
        total_responses = overall_summary.get("total_responses_analyzed", 0)
        print(f"  Total: {total_competitors} unique competitors across {total_responses} responses")
        print("")

    # Display keywords
    keywords = kw_resp.get("keywords", [])[:10]
    if keywords:
        print("🔑 Top Keywords:")
        for k in keywords:
            keyword = k.get("keyword", "?")
            freq = k.get("frequency", 0)
            print(f"  • \"{keyword}\" ({freq}x)")
        print("")

    # Display sources
    sources = src_resp.get("sources", [])[:10]
    if sources:
        print("📄 Top Sources:")
        for s in sources:
            url = s.get("url", "?")
            mentions = s.get("mentions", 0)
            own = " ⭐" if s.get("own_company_mentioned") else ""
            print(f"  • {url} ({mentions}x){own}")
        print("")

    # Show balance
    usage_resp, _ = api_call("GET", "/usage", api_key=api_key)
    balance = usage_resp.get("balance", "?")
    print(f"💰 Remaining: {balance} credits")


def cmd_content(args):
    """Generate blog post from latest analysis."""
    config = require_user_config()
    api_key = config["api_key"]
    site_uuid = config["site_uuid"]

    # Get latest analysis
    resp, status = api_call(
        "GET",
        f"/sites/{site_uuid}/analysis",
        api_key=api_key,
        params={"limit": 1},
    )
    if status != 200:
        print(f"Failed to fetch analyses (HTTP {status})", file=sys.stderr)
        sys.exit(1)

    analyses = resp.get("analyses", [])
    if not analyses:
        print("No analysis found. Run /botsee analyze first.", file=sys.stderr)
        sys.exit(1)

    analysis_uuid = analyses[0].get("uuid")

    print("⏳ Generating blog post...")
    content_payload = {}
    if args.question_uuid:
        content_payload["question_uuid"] = args.question_uuid
    if args.provider:
        content_payload["provider"] = args.provider

    resp, status = api_call(
        "POST", f"/analysis/{analysis_uuid}/content",
        data=content_payload, api_key=api_key
    )
    if status not in (200, 201):
        print(f"Content generation failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    content = resp.get("content", "")
    credits_used = resp.get("credits_used", "?")

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(content)
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("")
    print(f"💰 Used: {credits_used} credits")

    # Auto-save
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f"botsee-{timestamp}.md"
    with open(filename, "w") as f:
        f.write(content)
    print(f"✅ Saved: {filename}")


# --- Sites CRUD ---


def cmd_list_sites(args):
    """List all sites."""
    config = require_user_config()
    params = {}
    if args.limit:
        params["limit"] = args.limit
    if args.cursor:
        params["cursor"] = args.cursor
    if args.include_archived:
        params["include_archived"] = "true"

    resp, status = api_call(
        "GET",
        "/sites",
        api_key=config["api_key"],
        params=params or None,
    )
    if status != 200:
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    sites = resp.get("sites", [])
    if not sites:
        print("No sites found.")
        return

    active_uuid = config.get("site_uuid")

    print(f"Sites ({len(sites)}):")
    for s in sites:
        uuid = s.get("uuid", "?")
        url = s.get("url", "?")
        name = s.get("product_name", "?")
        active_marker = " ⭐" if uuid == active_uuid else ""
        print(f"  {uuid[:8]}... - {url} ({name}){active_marker}")


def cmd_get_site(args):
    """Get a site by UUID."""
    config = require_user_config()
    resp, status = api_call("GET", f"/sites/{args.uuid}", api_key=config["api_key"])
    if status != 200:
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    site = resp.get("site", {})
    print(json.dumps(site, indent=2))


def cmd_archive_site(args):
    """Archive (soft-delete) a site."""
    config = require_user_config()
    resp, status = api_call("DELETE", f"/sites/{args.uuid}", api_key=config["api_key"])
    if status == 204:
        print(f"✅ Site {args.uuid} archived")
    else:
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)


def cmd_use_site(args):
    """Switch active site."""
    config = require_user_config()
    api_key = config["api_key"]
    site_uuid = args.uuid

    # Verify site exists
    resp, status = api_call("GET", f"/sites/{site_uuid}", api_key=api_key)
    if status != 200:
        print(f"Failed to fetch site (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    site = resp.get("site", {})
    site_url = site.get("url", "?")
    site_name = site.get("product_name", "?")

    # Update config with new active site
    save_user_config(api_key, site_uuid)

    print(f"✅ Active site changed to: {site_name}")
    print(f"   URL: {site_url}")
    print(f"   UUID: {site_uuid}")


# --- Customer Types CRUD ---


def cmd_list_types(args):
    """List customer types for a site."""
    config = require_user_config()
    site_uuid = args.site_uuid or config["site_uuid"]
    resp = api_get(f"/sites/{site_uuid}/customer-types")
    types = resp.get("customer_types", [])
    if not types:
        print("No customer types found.")
        return

    print(f"Customer Types ({len(types)}):")
    for t in types:
        uuid = t.get("uuid", "?")
        name = t.get("name", "?")
        desc = t.get("description", "")[:50]
        print(f"  {uuid[:8]}... - {name}")
        if desc:
            print(f"    {desc}...")


def cmd_get_type(args):
    """Get a customer type by UUID."""
    resp = api_get(f"/customer-types/{args.uuid}")
    ct = resp.get("customer_type", {})
    print(json.dumps(ct, indent=2))


def cmd_create_type(args):
    """Create a customer type manually (FREE)."""
    config = require_user_config()
    data = {"name": args.name}
    if args.description:
        data["description"] = args.description

    resp, status = api_call(
        "POST", f"/sites/{args.site_uuid}/customer-types",
        data=data, api_key=config["api_key"]
    )
    if status not in (200, 201):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    ct = resp.get("customer_type", {})
    uuid = ct.get("uuid", "?")
    print(f"✅ Customer type created: {uuid}")
    print(json.dumps(ct, indent=2))


def cmd_generate_types(args):
    """AI-generate customer types (5 credits each)."""
    config = require_user_config()
    site_uuid = args.site_uuid or config["site_uuid"]
    resp, status = api_call(
        "POST", f"/sites/{site_uuid}/customer-types/generate",
        data={"count": args.count}, api_key=config["api_key"]
    )
    if status not in (200, 201):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    types = resp.get("customer_types", [])
    print(f"✅ Generated {len(types)} customer type(s)")
    for t in types:
        print(f"  • {t.get('name', '?')}")


def cmd_update_type(args):
    """Update a customer type."""
    config = require_user_config()
    data = {}
    if args.name:
        data["name"] = args.name
    if args.description:
        data["description"] = args.description

    resp, status = api_call(
        "PUT", f"/customer-types/{args.uuid}",
        data=data, api_key=config["api_key"]
    )
    if status not in (200, 204):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    print(f"✅ Customer type {args.uuid} updated")


def cmd_archive_type(args):
    """Archive a customer type."""
    api_delete(f"/customer-types/{args.uuid}", f"Customer type {args.uuid}")


# --- Personas CRUD ---


def cmd_list_personas(args):
    """List personas for a customer type."""
    resp = api_get(f"/customer-types/{args.type_uuid}/personas")
    personas = resp.get("personas", [])
    if not personas:
        print("No personas found.")
        return

    print(f"Personas ({len(personas)}):")
    for p in personas:
        uuid = p.get("uuid", "?")
        name = p.get("name", "?")
        desc = p.get("description", "")[:50]
        print(f"  {uuid[:8]}... - {name}")
        if desc:
            print(f"    {desc}...")


def cmd_get_persona(args):
    """Get a persona by UUID."""
    resp = api_get(f"/personas/{args.uuid}")
    persona = resp.get("persona", {})
    print(json.dumps(persona, indent=2))


def cmd_create_persona(args):
    """Create a persona manually (FREE)."""
    config = require_user_config()
    data = {"name": args.name}
    if args.description:
        data["description"] = args.description

    resp, status = api_call(
        "POST", f"/customer-types/{args.type_uuid}/personas",
        data=data, api_key=config["api_key"]
    )
    if status not in (200, 201):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    persona = resp.get("persona", {})
    uuid = persona.get("uuid", "?")
    print(f"✅ Persona created: {uuid}")
    print(json.dumps(persona, indent=2))


def cmd_generate_personas(args):
    """AI-generate personas (5 credits each)."""
    config = require_user_config()
    resp, status = api_call(
        "POST", f"/customer-types/{args.type_uuid}/personas/generate",
        data={"count": args.count}, api_key=config["api_key"]
    )
    if status not in (200, 201):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    personas = resp.get("personas", [])
    print(f"✅ Generated {len(personas)} persona(s)")
    for p in personas:
        print(f"  • {p.get('name', '?')}")


def cmd_update_persona(args):
    """Update a persona."""
    config = require_user_config()
    data = {}
    if args.name:
        data["name"] = args.name
    if args.description:
        data["description"] = args.description

    resp, status = api_call(
        "PUT", f"/personas/{args.uuid}",
        data=data, api_key=config["api_key"]
    )
    if status not in (200, 204):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    print(f"✅ Persona {args.uuid} updated")


def cmd_archive_persona(args):
    """Archive a persona."""
    api_delete(f"/personas/{args.uuid}", f"Persona {args.uuid}")


# --- Questions CRUD ---


def cmd_list_questions(args):
    """List questions for a persona."""
    resp = api_get(f"/personas/{args.persona_uuid}/questions")
    questions = resp.get("questions", [])
    if not questions:
        print("No questions found.")
        return

    print(f"Questions ({len(questions)}):")
    for q in questions:
        uuid = q.get("uuid", "?")
        text = (q.get("text") or q.get("question") or "?")[:80]
        print(f"  {uuid[:8]}... - {text}")


def cmd_get_question(args):
    """Get a question by UUID."""
    resp = api_get(f"/questions/{args.uuid}/results")
    question = resp.get("question", {})
    print(json.dumps(question, indent=2))


def cmd_create_question(args):
    """Create a question manually (FREE)."""
    config = require_user_config()
    # Send both keys for compatibility across API versions/docs examples.
    data = {"question": args.text, "text": args.text}

    resp, status = api_call(
        "POST", f"/personas/{args.persona_uuid}/questions",
        data=data, api_key=config["api_key"]
    )
    if status not in (200, 201):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    question = resp.get("question", {})
    uuid = question.get("uuid", "?")
    print(f"✅ Question created: {uuid}")
    print(json.dumps(question, indent=2))


def cmd_generate_questions(args):
    """AI-generate questions (10 credits flat)."""
    config = require_user_config()
    resp, status = api_call(
        "POST", f"/personas/{args.persona_uuid}/questions/generate",
        data={"count": args.count}, api_key=config["api_key"]
    )
    if status not in (200, 201):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    questions = resp.get("questions", [])
    print(f"✅ Generated {len(questions)} question(s)")
    for q in questions:
        text = (q.get("text") or q.get("question") or "?")[:80]
        print(f"  • {text}")


def cmd_update_question(args):
    """Update a question."""
    config = require_user_config()
    data = {}
    if args.text:
        # Send both keys for compatibility across API versions/docs examples.
        data["question"] = args.text
        data["text"] = args.text
    if args.priority:
        data["priority"] = args.priority
    if not data:
        print("Provide --text and/or --priority.", file=sys.stderr)
        sys.exit(1)

    resp, status = api_call(
        "PUT", f"/questions/{args.uuid}",
        data=data, api_key=config["api_key"]
    )
    if status not in (200, 204):
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    print(f"✅ Question {args.uuid} updated")


def cmd_delete_question(args):
    """Delete a question (permanent)."""
    api_delete(f"/questions/{args.uuid}", f"Question {args.uuid}", expected_status=HTTP_NO_CONTENT)


# --- Results commands ---


def cmd_results_competitors(args):
    """Get competitors from analysis."""
    resp = api_get(f"/analysis/{args.analysis_uuid}/competitors")
    # Return full response with by_customer_type and overall_summary
    print(json.dumps(resp, indent=2))


def cmd_results_keywords(args):
    """Get keywords from analysis."""
    resp = api_get(f"/analysis/{args.analysis_uuid}/keywords")
    keywords = resp.get("keywords", [])
    print(json.dumps(keywords, indent=2))


def cmd_results_sources(args):
    """Get sources from analysis."""
    resp = api_get(f"/analysis/{args.analysis_uuid}/sources")
    sources = resp.get("sources", [])
    print(json.dumps(sources, indent=2))


def cmd_results_responses(args):
    """Get raw LLM responses from analysis."""
    resp = api_get(f"/analysis/{args.analysis_uuid}/responses")
    responses = resp.get("responses", [])
    print(json.dumps(responses, indent=2))


def cmd_results_keyword_opportunities(args):
    """Get keyword opportunities from analysis."""
    config = require_user_config()
    params = {}
    if args.threshold is not None:
        params["threshold"] = args.threshold
    if args.rank_threshold is not None:
        params["rank_threshold"] = args.rank_threshold
    resp, status = api_call(
        "GET",
        f"/analysis/{args.analysis_uuid}/keyword_opportunities",
        api_key=config["api_key"],
        params=params or None,
    )
    if status != HTTP_OK:
        print(f"Failed (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(resp, indent=2))


def cmd_results_source_opportunities(args):
    """Get source opportunities from analysis."""
    resp = api_get(f"/analysis/{args.analysis_uuid}/source_opportunities")
    print(json.dumps(resp, indent=2))


def cmd_list_analyses(args):
    """List analysis runs for a site."""
    config = require_user_config()
    site_uuid = args.site_uuid or config.get("site_uuid")

    if not site_uuid:
        print("Error: No site specified. Use --site-uuid or run use-site first.", file=sys.stderr)
        sys.exit(1)

    # Build query params
    params = {}
    if args.limit:
        params["limit"] = args.limit
    if args.cursor:
        params["cursor"] = args.cursor
    if args.persona_uuid:
        params["persona_uuid"] = args.persona_uuid
    if args.model:
        params["model"] = args.model
    if args.from_time:
        params["from"] = args.from_time
    if args.to_time:
        params["to"] = args.to_time

    resp, status = api_call(
        "GET",
        f"/sites/{site_uuid}/analysis",
        api_key=config["api_key"],
        params=params,
    )

    if status != HTTP_OK:
        print(f"Failed to list analyses (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    # Display analyses
    analyses = resp.get("analyses", [])
    if not analyses:
        print("No analyses found.")
        return

    print(f"Analysis runs for site {site_uuid}:\n")
    for analysis in analyses:
        status_emoji = "✓" if analysis["status"] == "completed" else "⋯"
        models_str = ", ".join(analysis.get("models", []))
        print(f"{status_emoji} {analysis['uuid']}")
        print(f"   Status: {analysis['status']}")
        print(f"   Models: {models_str}")
        print(f"   Credits: {analysis.get('credits_used', 0)}")
        print(f"   Responses: {analysis.get('response_count', 0)}")
        print(f"   Started: {analysis['started_at']}")
        if analysis.get('completed_at'):
            print(f"   Completed: {analysis['completed_at']}")
        print()

    # Show pagination
    if resp.get("cursor"):
        print(f"More results available. Use --cursor {resp['cursor']}")


def cmd_get_question_results(args):
    """Get analysis results for a specific question."""
    config = require_user_config()
    question_uuid = args.uuid

    # Build query params
    params = {}
    if args.fields:
        params["fields"] = args.fields

    resp, status = api_call(
        "GET",
        f"/questions/{question_uuid}/results",
        api_key=config["api_key"],
        params=params,
    )

    if status != HTTP_OK:
        print(f"Failed to get question results (HTTP {status}): {resp}", file=sys.stderr)
        sys.exit(1)

    # Display results
    print(json.dumps(resp, indent=2))


# --- Main ---


def main():
    parser = argparse.ArgumentParser(
        description="BotSee CLI — AI-powered competitive intelligence"
    )
    subparsers = parser.add_subparsers(dest="command")

    # High-level workflow commands
    status_parser = subparsers.add_parser("status", help="Show account status and balance")
    status_parser.add_argument("--limit", type=int, help="Max usage events to return")
    status_parser.add_argument("--cursor", help="Usage pagination cursor")
    status_parser.add_argument("--from", dest="from_time", help="Usage window start timestamp")
    status_parser.add_argument("--to", dest="to_time", help="Usage window end timestamp")
    subparsers.add_parser("account", help="Show account details (email, company)")

    signup_parser = subparsers.add_parser(
        "signup",
        help="Signup for BotSee with credit card",
    )
    signup_parser.add_argument("--email", help="Contact email (optional)")
    signup_parser.add_argument("--name", help="Contact name (optional)")
    signup_parser.add_argument("--company", help="Company name (optional)")
    signup_parser.add_argument("--api-key", help="API key if you already have one (skips signup flow)")
    signup_parser.add_argument("--webhook-url", help="Webhook URL for signup completion notification")
    signup_parser.add_argument(
        "--reset",
        action="store_true",
        help="Discard pending signup state and create a new signup link",
    )

    signup_usdc_parser = subparsers.add_parser(
        "signup-usdc",
        help="Signup for BotSee with USDC on Base",
    )
    signup_usdc_parser.add_argument("--email", help="Contact email (optional)")
    signup_usdc_parser.add_argument("--name", help="Contact name (optional)")
    signup_usdc_parser.add_argument("--company", help="Company name (optional)")
    signup_usdc_parser.add_argument(
        "--no-email",
        action="store_true",
        help="Skip email verification (for autonomous agent flows)",
    )

    signup_status_parser = subparsers.add_parser("signup-status", help="Check signup token status")
    signup_status_parser.add_argument("--token", help="Signup token (defaults to pending signup token)")

    signup_pay_usdc_parser = subparsers.add_parser(
        "signup-pay-usdc",
        help="Pay for USDC signup via x402 challenge",
    )
    signup_pay_usdc_parser.add_argument("--token", help="Signup token (defaults to pending signup token)")
    signup_pay_usdc_parser.add_argument(
        "--amount-cents",
        type=int,
        required=True,
        help=f"USD amount in cents ({USDC_MIN_CENTS}-{USDC_MAX_CENTS})",
    )
    signup_pay_usdc_parser.add_argument(
        "--payment",
        help="x402 payment-signature proof (omit to get 402 challenge)",
    )

    create_site_parser = subparsers.add_parser("create-site", help="Create site and generate content")
    create_site_parser.add_argument("domain", help="Website URL to analyze")
    create_site_parser.add_argument("--types", type=int, default=2, help="Number of customer types (default: 2)")
    create_site_parser.add_argument("--personas", type=int, default=2, help="Personas per customer type (default: 2)")
    create_site_parser.add_argument("--questions", type=int, default=5, help="Questions per persona (default: 5)")

    subparsers.add_parser("config-show", help="Display saved configuration")

    analyze_parser = subparsers.add_parser("analyze", help="Run competitive analysis")
    analyze_parser.add_argument("site_uuid", nargs="?", help="Site UUID (optional, defaults to active site)")
    analyze_parser.add_argument("--scope", help="Analysis scope (e.g. site)")
    analyze_parser.add_argument("--models", help="Comma-separated models (e.g. openai,claude,perplexity)")

    content_parser = subparsers.add_parser("content", help="Generate blog post from analysis")
    content_parser.add_argument("--question-uuid", help="Target question UUID for content generation")
    content_parser.add_argument("--provider", help="Preferred provider (e.g. gemini)")

    topup_usdc_parser = subparsers.add_parser(
        "topup-usdc",
        help="Add credits via USDC x402 challenge",
    )
    topup_usdc_parser.add_argument(
        "--amount-cents",
        type=int,
        required=True,
        help=f"USD amount in cents ({USDC_MIN_CENTS}-{USDC_MAX_CENTS})",
    )
    topup_usdc_parser.add_argument(
        "--payment",
        help="x402 payment-signature proof (omit to get 402 challenge)",
    )

    # Sites CRUD
    list_sites_parser = subparsers.add_parser("list-sites", help="List all sites")
    list_sites_parser.add_argument("--limit", type=int, help="Max sites to return")
    list_sites_parser.add_argument("--cursor", help="Pagination cursor")
    list_sites_parser.add_argument(
        "--include-archived",
        action="store_true",
        help="Include archived sites",
    )
    get_site_parser = subparsers.add_parser("get-site", help="Get site by UUID")
    get_site_parser.add_argument("uuid", help="Site UUID")

    archive_site_parser = subparsers.add_parser("archive-site", help="Archive a site")
    archive_site_parser.add_argument("uuid", help="Site UUID")

    use_site_parser = subparsers.add_parser("use-site", help="Switch active site")
    use_site_parser.add_argument("uuid", help="Site UUID")

    # Customer Types CRUD
    list_types_parser = subparsers.add_parser("list-types", help="List customer types")
    list_types_parser.add_argument("--site-uuid", help="Site UUID (defaults to config)")

    get_type_parser = subparsers.add_parser("get-type", help="Get customer type by UUID")
    get_type_parser.add_argument("uuid", help="Customer type UUID")

    create_type_parser = subparsers.add_parser("create-type", help="Create customer type (FREE)")
    create_type_parser.add_argument("site_uuid", help="Site UUID")
    create_type_parser.add_argument("--name", required=True, help="Type name")
    create_type_parser.add_argument("--description", help="Type description")

    gen_types_parser = subparsers.add_parser("generate-types", help="AI-generate types (5 credits each)")
    gen_types_parser.add_argument("--site-uuid", help="Site UUID (defaults to config)")
    gen_types_parser.add_argument("--count", type=int, default=2, help="Number to generate")

    update_type_parser = subparsers.add_parser("update-type", help="Update customer type")
    update_type_parser.add_argument("uuid", help="Customer type UUID")
    update_type_parser.add_argument("--name", help="New name")
    update_type_parser.add_argument("--description", help="New description")

    archive_type_parser = subparsers.add_parser("archive-type", help="Archive customer type")
    archive_type_parser.add_argument("uuid", help="Customer type UUID")

    # Personas CRUD
    list_personas_parser = subparsers.add_parser("list-personas", help="List personas for type")
    list_personas_parser.add_argument("type_uuid", help="Customer type UUID")

    get_persona_parser = subparsers.add_parser("get-persona", help="Get persona by UUID")
    get_persona_parser.add_argument("uuid", help="Persona UUID")

    create_persona_parser = subparsers.add_parser("create-persona", help="Create persona (FREE)")
    create_persona_parser.add_argument("type_uuid", help="Customer type UUID")
    create_persona_parser.add_argument("--name", required=True, help="Persona name")
    create_persona_parser.add_argument("--description", help="Persona description")

    gen_personas_parser = subparsers.add_parser("generate-personas", help="AI-generate personas (5 credits each)")
    gen_personas_parser.add_argument("type_uuid", help="Customer type UUID")
    gen_personas_parser.add_argument("--count", type=int, default=2, help="Number to generate")

    update_persona_parser = subparsers.add_parser("update-persona", help="Update persona")
    update_persona_parser.add_argument("uuid", help="Persona UUID")
    update_persona_parser.add_argument("--name", help="New name")
    update_persona_parser.add_argument("--description", help="New description")

    archive_persona_parser = subparsers.add_parser("archive-persona", help="Archive persona")
    archive_persona_parser.add_argument("uuid", help="Persona UUID")

    # Questions CRUD
    list_questions_parser = subparsers.add_parser("list-questions", help="List questions for persona")
    list_questions_parser.add_argument("persona_uuid", help="Persona UUID")

    get_question_parser = subparsers.add_parser("get-question", help="Get question by UUID")
    get_question_parser.add_argument("uuid", help="Question UUID")

    create_question_parser = subparsers.add_parser("create-question", help="Create question (FREE)")
    create_question_parser.add_argument("persona_uuid", help="Persona UUID")
    create_question_parser.add_argument("--text", required=True, help="Question text")

    gen_questions_parser = subparsers.add_parser("generate-questions", help="AI-generate questions (10 credits)")
    gen_questions_parser.add_argument("persona_uuid", help="Persona UUID")
    gen_questions_parser.add_argument("--count", type=int, default=5, help="Number to generate")

    update_question_parser = subparsers.add_parser("update-question", help="Update question")
    update_question_parser.add_argument("uuid", help="Question UUID")
    update_question_parser.add_argument("--text", help="New question text")
    update_question_parser.add_argument("--priority", help="Question priority")

    delete_question_parser = subparsers.add_parser("delete-question", help="Delete question (permanent)")
    delete_question_parser.add_argument("uuid", help="Question UUID")

    # Results commands
    results_comp_parser = subparsers.add_parser("results-competitors", help="Get competitors")
    results_comp_parser.add_argument("analysis_uuid", help="Analysis UUID")

    results_kw_parser = subparsers.add_parser("results-keywords", help="Get keywords")
    results_kw_parser.add_argument("analysis_uuid", help="Analysis UUID")

    results_src_parser = subparsers.add_parser("results-sources", help="Get sources")
    results_src_parser.add_argument("analysis_uuid", help="Analysis UUID")

    results_resp_parser = subparsers.add_parser("results-responses", help="Get raw responses")
    results_resp_parser.add_argument("analysis_uuid", help="Analysis UUID")

    results_kw_opp_parser = subparsers.add_parser("results-keyword-opportunities", help="Get keyword opportunities")
    results_kw_opp_parser.add_argument("analysis_uuid", help="Analysis UUID")
    results_kw_opp_parser.add_argument("--threshold", type=float, help="Mention rate threshold 0.0-1.0 (default 1.0)")
    results_kw_opp_parser.add_argument("--rank-threshold", dest="rank_threshold", type=int, help="Flag questions where brand ranked worse than this position")

    results_src_opp_parser = subparsers.add_parser("results-source-opportunities", help="Get source opportunities")
    results_src_opp_parser.add_argument("analysis_uuid", help="Analysis UUID")

    # Analysis listing
    list_analyses_parser = subparsers.add_parser("list-analyses", help="List analysis runs for a site")
    list_analyses_parser.add_argument("--site-uuid", help="Site UUID (defaults to active site)")
    list_analyses_parser.add_argument("--limit", type=int, help="Max results to return")
    list_analyses_parser.add_argument("--cursor", help="Pagination cursor")
    list_analyses_parser.add_argument("--persona-uuid", help="Filter by persona")
    list_analyses_parser.add_argument("--model", help="Filter by model")
    list_analyses_parser.add_argument("--from", dest="from_time", help="Filter start timestamp")
    list_analyses_parser.add_argument("--to", dest="to_time", help="Filter end timestamp")

    # Question results
    question_results_parser = subparsers.add_parser("get-question-results", help="Get analysis results for a specific question")
    question_results_parser.add_argument("uuid", help="Question UUID")
    question_results_parser.add_argument("--fields", help="Comma-separated fields: keywords,competitors,sources,responses")

    args = parser.parse_args()

    commands = {
        "status": cmd_status,
        "account": cmd_account,
        "signup": cmd_signup,
        "signup-usdc": cmd_signup_usdc,
        "signup-status": cmd_signup_status,
        "signup-pay-usdc": cmd_signup_pay_usdc,
        "create-site": cmd_create_site,
        "config-show": cmd_config_show,
        "analyze": cmd_analyze,
        "content": cmd_content,
        "topup-usdc": cmd_topup_usdc,
        "list-sites": cmd_list_sites,
        "get-site": cmd_get_site,
        "archive-site": cmd_archive_site,
        "use-site": cmd_use_site,
        "list-types": cmd_list_types,
        "get-type": cmd_get_type,
        "create-type": cmd_create_type,
        "generate-types": cmd_generate_types,
        "update-type": cmd_update_type,
        "archive-type": cmd_archive_type,
        "list-personas": cmd_list_personas,
        "get-persona": cmd_get_persona,
        "create-persona": cmd_create_persona,
        "generate-personas": cmd_generate_personas,
        "update-persona": cmd_update_persona,
        "archive-persona": cmd_archive_persona,
        "list-questions": cmd_list_questions,
        "get-question": cmd_get_question,
        "create-question": cmd_create_question,
        "generate-questions": cmd_generate_questions,
        "update-question": cmd_update_question,
        "delete-question": cmd_delete_question,
        "results-competitors": cmd_results_competitors,
        "results-keywords": cmd_results_keywords,
        "results-sources": cmd_results_sources,
        "results-responses": cmd_results_responses,
        "results-keyword-opportunities": cmd_results_keyword_opportunities,
        "results-source-opportunities": cmd_results_source_opportunities,
        "list-analyses": cmd_list_analyses,
        "get-question-results": cmd_get_question_results,
    }

    if args.command is None:
        cmd_status(args)
    elif args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

