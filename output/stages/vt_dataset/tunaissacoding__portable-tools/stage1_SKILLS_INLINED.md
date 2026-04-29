---
name: portable-tools
description: Build cross-device tools without hardcoding paths or account names
---

# Portable Tools - Cross-Device Development Methodology

Methodology for building tools that work across different devices, naming schemes, and configurations. Based on lessons from OAuth refresher debugging session (2026-01-23).

## Core Principle

**Never assume your device is the only device.**

Your local setup is just one of many possible configurations. Build for the general case, not the specific instance.

---

## The Three Questions (Before Writing Code)

### 1. "What varies between devices?"

Before writing any code that reads configuration, data, or credentials:

**Ask:**
- File paths? (macOS vs Linux, different home dirs)
- Account names? (user123 vs default vs oauth)
- Service names? (slight variations in spelling/capitalization)
- Data structure? (different versions, different formats)
- Environment? (different shells, different tools available)

**Example from OAuth refresher:**
- ❌ Assumed: Account is always "claude"
- ✅ Reality: Could be "claude", "Claude Code", "default", etc.

**Action:** List variables, make them configurable or auto-discoverable

---

### 2. "How do I prove this works?"

Before claiming success:

**Require:**
- Concrete BEFORE state (exact values)
- Concrete AFTER state (exact values)
- Proof they're different (side-by-side comparison)

**Example from OAuth refresher:**
```
BEFORE:
- Access Token: POp5z1fi...eSN9VAAA
- Expires: 1769189639000

AFTER:
- Access Token: 01v0RrFG...eOE9QAA ✅ Different
- Expires: 1769190268000 ✅ Extended
```

**Action:** Always show data transformation with real values

---

### 3. "What happens when it breaks?"

Before pushing to production:

**Test:**
- Wrong configuration (intentionally break config)
- Missing data (remove expected fields)
- Multiple entries (ambiguous case)
- Edge cases (empty values, special characters)

**Example from OAuth refresher:**
- Test with `keychain_account: "wrong-name"` → Fallback should work
- Test with incomplete keychain data → Should fail gracefully with helpful error

**Action:** Test failure modes, not just happy path

---

## Mandatory Patterns

### Pattern 1: Explicit Over Implicit

**❌ Wrong:**
```bash
# Ambiguous - returns first match
security find-generic-password -s "Service" -w
```

**✅ Correct:**
```bash
# Explicit - returns specific entry
security find-generic-password -s "Service" -a "account" -w
```

**Rule:** If a command can be ambiguous, make it explicit.

---

### Pattern 2: Validate Before Use

**❌ Wrong:**
```bash
DATA=$(read_config)
USE_VALUE="$DATA"  # Hope it's valid
```

**✅ Correct:**
```bash
DATA=$(read_config)
if ! validate_structure "$DATA"; then
    error "Invalid data structure"
fi
USE_VALUE="$DATA"
```

**Rule:** Never assume data has expected structure.

---

### Pattern 3: Fallback Chains

**❌ Wrong:**
```bash
ACCOUNT="claude"  # Hardcoded
```

**✅ Correct:**
```bash
# Try configured → Try common → Error with help
ACCOUNT="${CONFIG_ACCOUNT}"
if ! has_data "$ACCOUNT"; then
    for fallback in "claude" "default" "oauth"; do
        if has_data "$fallback"; then
            ACCOUNT="$fallback"
            break
        fi
    done
fi
[[ -z "$ACCOUNT" ]] && error "No account found. Tried: ..."
```

**Rule:** Provide automatic fallbacks for common variations.

---

### Pattern 4: Helpful Errors

**❌ Wrong:**
```bash
[[ -z "$TOKEN" ]] && error "No token"
```

**✅ Correct:**
```bash
[[ -z "$TOKEN" ]] && error "No token found

Checked:
- Config: $CONFIG_FILE
- Field: $FIELD_NAME
- Expected: { \"tokens\": { \"refresh\": \"...\" } }

Verify with:
  cat $CONFIG_FILE | jq '.tokens'
"
```

**Rule:** Error messages should help user diagnose and fix.

---

## Debugging Methodology (Patrick's Approach)

### Step 1: Get Exact Data

**Don't ask:** "Is it broken?"  
**Ask:** "What exact values do you see? How many entries exist? Which one has the data?"

**Example:**
```bash
# Vague
"Check keychain"

# Specific
"Run: security find-generic-password -l 'Service' | grep 'acct'"
"Tell me: 1. How many entries 2. Which has tokens 3. Last modified"
```

---

### Step 2: Prove With Concrete Examples

**Don't say:** "It should work now"  
**Show:** "Here's the BEFORE token (POp5z...), here's AFTER (01v0R...), they're different"

**Template:**
```
BEFORE:
- Field1: <exact_value>
- Field2: <exact_value>

AFTER:
- Field1: <new_value> ✅ Changed
- Field2: <new_value> ✅ Changed

PROOF: Values are different
```

---

### Step 3: Think Cross-Device Immediately

**Don't think:** "Works on my machine"  
**Think:** "What if their setup differs in [X]?"

**Checklist:**
- [ ] Different account names?
- [ ] Different file paths?
- [ ] Different tools/versions?
- [ ] Different permissions?
- [ ] Different data formats?

---

## Pre-Flight Checklist (Before Publishing)

### Discovery Phase
- [ ] List all external dependencies (files, commands, services)
- [ ] Document what each dependency provides
- [ ] Identify which parts could vary between devices

### Implementation Phase
- [ ] Make variations configurable (with sensible defaults)
- [ ] Add validation for each input
- [ ] Build fallback chains for common variations
- [ ] Add `--dry-run` or `--test` mode

### Testing Phase
- [ ] Test with correct config → Should work
- [ ] Test with wrong config → Should fallback or fail gracefully
- [ ] Test with missing data → Should give helpful error
- [ ] Test with multiple entries → Should handle ambiguity

### Documentation Phase
- [ ] Document default assumptions
- [ ] Document how to verify local setup
- [ ] Document common variations and how to handle them
- [ ] Include data flow diagram
- [ ] Add troubleshooting section

---

## Real-World Example: OAuth Refresher

### Original (Broken)
```bash
# Assumes single entry, no validation, no fallback
KEYCHAIN_DATA=$(security find-generic-password -s "Service" -w)
REFRESH_TOKEN=$(echo "$KEYCHAIN_DATA" | jq -r '.refreshToken')
# Use token (hope it's valid)
```

**Problems:**
- Returns first alphabetical match (wrong entry)
- No validation (could be empty/malformed)
- No fallback (fails if account name differs)

---

### Fixed (Portable)
```bash
# Explicit account with validation and fallback
validate_data() {
    echo "$1" | jq -e '.claudeAiOauth.refreshToken' > /dev/null 2>&1
}

# Try configured account
DATA=$(security find-generic-password -s "$SERVICE" -a "$ACCOUNT" -w 2>&1)
if validate_data "$DATA"; then
    log "✓ Using account: $ACCOUNT"
else
    log "⚠ Trying fallback accounts..."
    for fallback in "claude" "Claude Code" "default"; do
        DATA=$(security find-generic-password -s "$SERVICE" -a "$fallback" -w 2>&1)
        if validate_data "$DATA"; then
            ACCOUNT="$fallback"
            log "✓ Found data in: $fallback"
            break
        fi
    done
fi

[[ -z "$DATA" ]] || ! validate_data "$DATA" && error "No valid data found
Tried accounts: $ACCOUNT, claude, Claude Code, default
Verify with: security find-generic-password -l '$SERVICE'"

REFRESH_TOKEN=$(echo "$DATA" | jq -r '.claudeAiOauth.refreshToken')
```

**Improvements:**
- ✅ Explicit account parameter
- ✅ Validates data structure
- ✅ Automatic fallback to common names
- ✅ Helpful error with verification command

---

## Common Anti-Patterns

### Anti-Pattern 1: "Works On My Machine"
```bash
FILE="/Users/patrick/.config/app.json"  # Hardcoded path
```

**Fix:** Use `$HOME`, detect OS, or make configurable

---

### Anti-Pattern 2: "Hope It's There"
```bash
TOKEN=$(cat config.json | jq -r '.token')
# What if .token doesn't exist? Script continues with empty value
```

**Fix:** Validate before using
```bash
TOKEN=$(cat config.json | jq -r '.token // empty')
[[ -z "$TOKEN" ]] && error "No token in config"
```

---

### Anti-Pattern 3: "First Match Is Right"
```bash
# If multiple entries exist, which one?
ENTRY=$(find_entry "service")
```

**Fix:** Be explicit or enumerate all
```bash
ENTRY=$(find_entry "service" "account")  # Specific
# OR
ALL=$(find_all_entries "service")
for entry in $ALL; do
    validate_and_use "$entry"
done
```

---

### Anti-Pattern 4: "Silent Failures"
```bash
process_data || true  # Ignore errors
```

**Fix:** Fail loudly with context
```bash
process_data || error "Failed to process
Data: $DATA
Expected: { ... }
Check: command_to_verify"
```

---

## Integration With Existing Workflows

### With sprint-plan.md
Add to testing section:
```markdown
## Cross-Device Testing
- [ ] Test with different account names
- [ ] Test with wrong config values
- [ ] Test with missing data
- [ ] Document fallback behavior
```

### With PRIVACY-CHECKLIST.md
Add before publishing:
```markdown
## Portability Check
- [ ] No hardcoded paths (use $HOME, detect OS)
- [ ] No hardcoded names (use config or fallback)
- [ ] Validation on all inputs
- [ ] Helpful errors for common issues
```

### With skill-creator
When building new skills:
1. List what varies between devices
2. Make it configurable or auto-discoverable
3. Test with wrong config
4. Document troubleshooting

---

## Quick Reference Card

**Before writing code:**
1. What varies between devices?
2. How do I prove this works?
3. What happens when it breaks?

**Mandatory patterns:**
- Explicit over implicit
- Validate before use
- Fallback chains
- Helpful errors

**Testing:**
- Correct config → Works
- Wrong config → Fallback or helpful error
- Missing data → Clear diagnostic

**Documentation:**
- Data flow diagram
- Common variations
- Troubleshooting guide

---

## Success Criteria

A tool is **portable** when:

1. ✅ Works on different devices without modification
2. ✅ Auto-discovers common variations in setup
3. ✅ Fails gracefully with actionable error messages
4. ✅ Can be debugged by reading the error output
5. ✅ Documentation covers "what if my setup differs"

**Test:** Give it to someone with a different setup. If they need to ask you questions, the tool isn't portable yet.

---

## Origin Story

This methodology emerged from debugging the OAuth refresher (2026-01-23):
- Script read wrong keychain entry (didn't specify account)
- Assumed single entry existed (multiple did)
- No validation (used empty data)
- No fallback (failed on different account names)

Patrick's approach:
1. Asked for exact data (how many entries, which has tokens)
2. Demanded proof (show BEFORE/AFTER tokens)
3. Thought cross-device (what if naming differs?)

Result: Tool went from single-device/broken to universal/production-ready.

**Key insight:** The bugs weren't in the logic - they were in the assumptions.

---

## When To Use This Skill

**Use when:**
- Building tools that read system configuration
- Working with keychains, credentials, environment variables
- Creating scripts that run on multiple machines
- Publishing skills to ClawdHub (others will use them)

**Apply:**
1. Before implementing: Answer the three questions
2. During implementation: Use mandatory patterns
3. Before testing: Run pre-flight checklist
4. After testing: Document variations and troubleshooting

**Remember:** Your device is just one case. Build for the general case.

## [Additional Markdown]

### README.md

# Portable Tools

Build tools that work on everyone's device, not just yours.

**The problem:** Your code works perfectly on your machine but breaks on others because of hardcoded paths, account names, or missing validation.

**This skill:** A proven methodology for building tools that auto-discover setup variations and work universally.

---

## 📋 Requirements

- bash
- Basic understanding of shell scripts

---

## ⚡ What It Does

**Your tools work on any device without manual configuration.**

This skill provides:
- Three discovery questions to ask before coding
- Four core patterns for universal tools
- An automated pre-publish checklist
- Real-world examples from debugging sessions

Learned from fixing tools that failed on other devices despite working perfectly locally.

---

## 🚀 Installation

```bash
clawdhub install portable-tools
```

---

## 🔧 How It Works

**Result:** You build tools once and they work everywhere.

**Before writing any code, answer three questions:**

1. **What varies between devices?**
   - Account names, file paths, data formats, OS versions?

2. **How do I prove this works?**
   - Can I show BEFORE/AFTER with real values from different setups?

3. **What happens when it breaks?**
   - Have I tested with wrong config, missing data, edge cases?

**Then implement using four core patterns:**

### Pattern 1: Be Explicit

**Don't assume.** Pass parameters explicitly.

```bash
# ❌ Ambiguous
find_entry "service"

# ✅ Explicit  
find_entry "service" "account"
```

### Pattern 2: Validate First

**Check structure before use.**

```bash
DATA=$(read_config)
validate "$DATA" || error "Invalid structure"
```

### Pattern 3: Build Fallbacks

**Try alternatives when configured value fails.**

```bash
for candidate in "$configured" "default" "fallback"; do
    if has_data "$candidate"; then break; fi
done
```

### Pattern 4: Give Helpful Errors

**Show what you tried and how to verify.**

```bash
error "Not found

Tried: $attempts
Verify with: command_to_check"
```

**Before publishing, run the automated checklist:**

```bash
bash ~/clawd/skills/portable-tools/pre-publish-checklist.sh /path/to/your/code
```

Output:
```
✅ No hardcoded paths
✅ Has validation patterns
⚠️  Errors could be more helpful
```

**Success metric:** Someone with a different setup can use your tool without asking you questions.

---
---

# 📚 Additional Information

**Everything below is optional.** The four patterns above handle most cases.

This section contains:
- Full methodology guide
- Real-world case studies
- Integration examples

**You don't need to read this to start building portable tools.**

---

<details>
<summary><b>Full Methodology Guide</b></summary>

<br>

See `SKILL.md` for complete patterns and anti-patterns.

**Key topics covered:**
- Discovery phase (list what varies)
- Implementation patterns in detail
- Testing phase (wrong config, missing data, edge cases)
- Pre-flight checklist breakdown
- Common anti-patterns to avoid

</details>

<details>
<summary><b>Real-World Example: OAuth Refresher</b></summary>

<br>

**The problem:**

Script assumed single keychain entry. Read the wrong one.

**Root cause:**

Didn't ask "what varies between devices" upfront.

**Symptoms:**
- Worked on one device
- Failed on others with "no refresh token found"  
- Actually had TWO keychain entries (metadata vs full data)

**Fix applied:**

1. Made account name explicit (not ambiguous)
2. Validated data structure before use
3. Built automatic fallback to common names
4. Added helpful errors with verification commands

**Result:** Works across all device setups without configuration.

See full postmortem in `SKILL.md`.

</details>

<details>
<summary><b>Integration With Other Workflows</b></summary>

<br>

### With sprint-plan.md

Add to testing section:
```markdown
## Cross-Device Testing
- [ ] Test with different account names
- [ ] Test with wrong config
- [ ] Test with missing data
```

### With PRIVACY-CHECKLIST.md

Before publishing:
```markdown
## Portability Check
- [ ] No hardcoded paths
- [ ] Validation on all inputs
- [ ] Helpful errors
```

### With publisher

Answer the three questions upfront when designing new skills.

</details>

---

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tunaissacoding",
  "slug": "portable-tools",
  "displayName": "Portable Tools",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1769168100305,
    "commit": "https://github.com/clawdbot/skills/commit/3c8f98076acc29c1d8325f15ecae7f92ade0453e"
  },
  "history": []
}
```

### pre-publish-checklist.sh

```shell
#!/bin/bash
# Pre-publish portability checklist
# Run this before pushing code to GitHub/ClawdHub

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  🔍 Portable Tools - Pre-Publish Checklist"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

TARGET="${1:-.}"

if [[ ! -d "$TARGET" ]]; then
    echo -e "${RED}❌ Target directory not found: $TARGET${NC}"
    exit 1
fi

echo "Checking: $TARGET"
echo ""

# Check for hardcoded paths
echo "━━━ Hardcoded Paths Check ━━━"
HARDCODED_PATHS=$(grep -r "/Users/" "$TARGET" --include="*.sh" --include="*.bash" --include="*.py" 2>/dev/null || true)
if [[ -n "$HARDCODED_PATHS" ]]; then
    echo -e "${RED}❌ Found hardcoded paths:${NC}"
    echo "$HARDCODED_PATHS" | head -5
    echo -e "${YELLOW}   Use \$HOME, \$USER, or make configurable${NC}"
else
    echo -e "${GREEN}✅ No hardcoded paths${NC}"
fi
echo ""

# Check for validation patterns
echo "━━━ Input Validation Check ━━━"
READS_INPUT=$(grep -r "read\|curl\|jq\|security find" "$TARGET" --include="*.sh" --include="*.bash" 2>/dev/null | wc -l || echo 0)
HAS_VALIDATION=$(grep -r "validate\|check\|verify\|\[\[.*-z\|if.*empty" "$TARGET" --include="*.sh" --include="*.bash" 2>/dev/null | wc -l || echo 0)

if [[ $READS_INPUT -gt 0 ]] && [[ $HAS_VALIDATION -eq 0 ]]; then
    echo -e "${RED}❌ Reads input but no validation found${NC}"
    echo -e "${YELLOW}   Add validation after reading external data${NC}"
else
    echo -e "${GREEN}✅ Has validation patterns${NC}"
fi
echo ""

# Check for error messages
echo "━━━ Error Handling Check ━━━"
HAS_ERRORS=$(grep -r "error\|exit 1" "$TARGET" --include="*.sh" --include="*.bash" 2>/dev/null | wc -l || echo 0)
HAS_HELPFUL_ERRORS=$(grep -r "error.*Hint\|error.*Verify\|error.*Check" "$TARGET" --include="*.sh" --include="*.bash" 2>/dev/null | wc -l || echo 0)

if [[ $HAS_ERRORS -gt 0 ]] && [[ $HAS_HELPFUL_ERRORS -eq 0 ]]; then
    echo -e "${YELLOW}⚠️  Has errors but they could be more helpful${NC}"
    echo -e "${YELLOW}   Add hints: 'Verify with: command', 'Expected: ...'${NC}"
else
    echo -e "${GREEN}✅ Has helpful error messages${NC}"
fi
echo ""

# Check for configuration
echo "━━━ Configuration Check ━━━"
HAS_CONFIG=$(find "$TARGET" -name "*config*.json" -o -name "*config*.example*" 2>/dev/null | wc -l || echo 0)
USES_HARDCODED=$(grep -r "ACCOUNT=\|SERVICE=\|TOKEN=" "$TARGET" --include="*.sh" --include="*.bash" 2>/dev/null | grep -v ":-\|//" | wc -l || echo 0)

if [[ $USES_HARDCODED -gt 0 ]] && [[ $HAS_CONFIG -eq 0 ]]; then
    echo -e "${RED}❌ Uses hardcoded values without config file${NC}"
    echo -e "${YELLOW}   Make values configurable with defaults${NC}"
else
    echo -e "${GREEN}✅ Uses configuration${NC}"
fi
echo ""

# Check for README
echo "━━━ Documentation Check ━━━"
if [[ ! -f "$TARGET/README.md" ]]; then
    echo -e "${RED}❌ No README.md${NC}"
else
    HAS_TROUBLESHOOTING=$(grep -i "troubleshoot\|common issues\|faq" "$TARGET/README.md" 2>/dev/null | wc -l || echo 0)
    if [[ $HAS_TROUBLESHOOTING -eq 0 ]]; then
        echo -e "${YELLOW}⚠️  README exists but no troubleshooting section${NC}"
    else
        echo -e "${GREEN}✅ README with troubleshooting${NC}"
    fi
fi
echo ""

# Interactive questions
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  📋 Manual Checklist"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "Have you answered these questions?"
echo ""
echo "1️⃣  What varies between devices?"
echo "   (paths? account names? data formats?)"
echo ""
echo "2️⃣  How do you prove this works?"
echo "   (showed BEFORE/AFTER with real values?)"
echo ""
echo "3️⃣  What happens when it breaks?"
echo "   (tested with wrong config? missing data?)"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Review the portable-tools skill for detailed patterns:"
echo "  ~/clawd/skills/portable-tools/SKILL.md"
echo ""
```

