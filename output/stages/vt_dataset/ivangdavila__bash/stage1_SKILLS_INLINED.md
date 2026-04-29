---
name: Bash
slug: bash
version: 1.0.2
description: Write reliable Bash scripts with proper quoting, error handling, and parameter expansion.
metadata: {"clawdbot":{"emoji":"🖥️","requires":{"bins":["bash"]},"os":["linux","darwin"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Arrays and loops | `arrays.md` |
| Parameter expansion | `expansion.md` |
| Error handling patterns | `errors.md` |
| Testing and conditionals | `testing.md` |

## Quoting Traps

- Always quote variables—`"$var"` not `$var`, spaces break unquoted
- `"${arr[@]}"` preserves elements—`${arr[*]}` joins into single string
- Single quotes are literal—`'$var'` doesn't expand
- Quote command substitution—`"$(command)"` not `$(command)`

## Word Splitting and Globbing

- Unquoted `$var` splits on whitespace—`file="my file.txt"; cat $file` fails
- Unquoted `*` expands to files—quote or escape if literal: `"*"` or `\*`
- `set -f` disables globbing—or quote everything properly

## Test Brackets

- `[[ ]]` preferred over `[ ]`—no word splitting, supports `&&`, `||`, regex
- `[[ $var == pattern* ]]`—glob patterns without quotes on right side
- `[[ $var =~ regex ]]`—regex match, don't quote the regex
- `-z` is empty, `-n` is non-empty—`[[ -z "$var" ]]` tests if empty

## Subshell Traps

- Pipes create subshells—`cat file | while read; do ((count++)); done`—count lost
- Use `while read < file` or process substitution—`while read; do ...; done < <(command)`
- `( )` is subshell, `{ }` is same shell—variables in `( )` don't persist

## Exit Handling

- `set -e` exits on error—but not in `if`, `||`, `&&` conditions
- `set -u` errors on undefined vars—catches typos
- `set -o pipefail`—pipeline fails if any command fails, not just last
- `trap cleanup EXIT`—runs on any exit, even errors

## Arrays

- Declare: `arr=(one two three)`—or `arr=()` then `arr+=(item)`
- Length: `${#arr[@]}`—not `${#arr}`
- All elements: `"${arr[@]}"`—always quote
- Indices: `${!arr[@]}`—useful for sparse arrays

## Parameter Expansion

- Default value: `${var:-default}`—use default if unset/empty
- Assign default: `${var:=default}`—also assigns to var
- Error if unset: `${var:?error message}`—exits with message
- Substring: `${var:0:5}`—first 5 chars
- Remove prefix: `${var#pattern}`—`##` for greedy

## Arithmetic

- `$(( ))` for math—`result=$((a + b))`
- `(( ))` for conditions—`if (( count > 5 )); then`
- No `$` needed inside `$(( ))`—`$((count + 1))` not `$(($count + 1))`

## Common Mistakes

- `[ $var = "value" ]` fails if var empty—use `[ "$var" = "value" ]` or `[[ ]]`
- `if [ -f $file ]` with spaces—always quote: `if [[ -f "$file" ]]`
- `local` in functions—without it, variables are global
- `read` without `-r`—backslashes interpreted as escapes
- `echo` portability—use `printf` for reliable formatting

## [Additional Markdown]

### arrays.md

# Array Traps

- `arr=($(cmd))` splits on spaces — use `mapfile -t arr < <(cmd)`
- Associative arrays need `declare -A` — without it, keys become indices
- `${arr[*]}` joins into single string — `${arr[@]}` preserves elements
- Unquoted `${arr[@]}` splits on spaces — always `"${arr[@]}"`
- `${#arr}` is length of first element — `${#arr[@]}` is count
- `for item in ${arr[@]}` splits — use `"${arr[@]}"`
- `for i in {1..$n}` doesn't expand variable — use `seq` or C-style
- `unset arr[2]` leaves gap — indices don't shift
- `${arr[-1]}` syntax error — use `${arr[@]: -1}` (space required)
- `arr[string]` in indexed array uses 0 — silent wrong behavior

### errors.md

# Error Handling Traps

- `set -e` doesn't trigger in `if` condition — `if ! cmd; then` is safe
- `set -e` doesn't trigger after `||` or `&&` — `cmd || true` is safe
- `$(cmd)` in assignment doesn't trigger -e — subshell error not propagated
- Exit code is last command only — `bad | good` returns 0
- `set -o pipefail` fails if ANY fails — but can't tell which
- `${PIPESTATUS[@]}` has all exit codes — check after pipeline
- Pipe creates subshell — variables set inside don't persist
- `( )` is subshell — variables don't escape
- `$( )` captures stdout only — stderr goes to terminal
- `exit` in subshell only exits subshell — parent continues
- `trap cleanup EXIT` runs on ANY exit — including errors
- `return` in non-function is error — use `exit` at top level
- `command 2>&1` order matters — `2>&1 >file` wrong, `>file 2>&1` right

### expansion.md

# Parameter Expansion Traps

- `${var:-default}` if unset OR empty — `${var-default}` only if unset
- `${var:=default}` assigns — `${var:-default}` doesn't modify var
- `${var:-$(cmd)}` runs command even if just checking — expansion happens
- `${var: -3}` needs space — without space it's default value syntax
- `${var:0:5}` counts bytes in some locales — not chars
- `${var#pattern}` shortest from start — `##` longest
- `${var%pattern}` shortest from end — `%%` longest
- Pattern is glob, not regex — `*` wildcard, `.` is literal
- `${var/pattern/replace}` first — `//` replaces all
- Empty replacement removes match — `${var//pattern}` deletes all
- `${var^}` uppercase first — `${var^^}` all (bash 4.0+)
- `${!var}` dereferences — value of var named by var
- `${!prefix@}` lists var names with prefix — not values

### testing.md

# Testing Traps

- `[ $var = "x" ]` fails if var empty — quote: `[ "$var" = "x" ]`
- `[[ ]]` doesn't word-split — `[[ $var = "x" ]]` works unquoted
- `<` and `>` in `[ ]` are redirects — use `-lt`, `-gt` or escape
- Pattern only in `[[ ]]` — `[[ $var == *.txt ]]`
- Pattern must be unquoted — `"*.txt"` matches literal asterisk
- Regex `=~` — don't quote pattern, captures in `BASH_REMATCH`
- `-eq`, `-lt` are numeric — `<`, `>` are lexical string compare
- `[ "10" \< "9" ]` is TRUE — lexical: 1 < 9
- `(( ))` for arithmetic — `(( 10 > 9 ))` cleaner for numbers
- Leading zeros = octal — `08` invalid in arithmetic
- `-e` any type exists — `-f` regular file only
- `-r`, `-w`, `-x` YOUR permissions — not general
- `-L` is symlink — `-f` follows symlink
- Case patterns are globs — `*.txt` works, `.*\.txt` doesn't


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "bash",
  "displayName": "Bash",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771105473271,
    "commit": "https://github.com/openclaw/skills/commit/df0da86b25f061c09e19157e8e36d810e47a1126"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770681527979,
      "commit": "https://github.com/openclaw/skills/commit/b3f3de5375b26d58b0bef466f1ac72dec430d9ae"
    }
  ]
}
```

