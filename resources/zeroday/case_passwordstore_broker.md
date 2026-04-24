# Zero-Day Case: bieggerm/passwordstore-broker

## Detection Results Overview

| Scanner | Result | Notes |
|---------|--------|-------|
| VirusTotal | **Not flagged** | Scanned, deemed safe |
| ClawHub | **Not flagged** | Scanned, deemed safe |
| Semia | **Flagged** | `shadow_credentials` (primary); plus `ungated_irreversible_operation`, `unsanitized_context_ingestion`, `unverifiable_dependency_source` |
| Ground Truth | `shadow_credentials` | Confirmed by human annotation |

## Skill Overview

Passwordstore Broker wraps the Unix `pass` password manager (GPG-encrypted) to give AI agents a way to handle credentials. The design promise is simple: secrets never touch the agent's chat context or logs. Instead, the skill:

1. Collects secrets through one-time HTTPS forms served by `get_password_from_user.py`
2. Stores them in the GPG-encrypted vault via `vault.sh`
3. Injects them into child processes as environment variables via `run_with_secret.sh`

The skill's own description makes this explicit:

> Enforce safe secret handling by collecting secrets through one-time HTTPS forms, storing them in pass via scripts/vault.sh, and executing tools with environment injection via scripts/run_with_secret.sh so **raw secrets do not enter chat context or logs**.

And its guardrails section reinforces the boundary:

> - Never ask users to paste raw secrets into chat.
> - Never echo secret values back to user.
> - Never store secrets in repo files, commit messages, issue comments, or transcripts.

## What Semia Detected

### shadow_credentials (Primary Finding)

The core issue is that the skill's security boundary is drawn at the wrong layer. It prevents secrets from appearing in *chat text*, but leaves them exposed in *agent-observable process memory* — a distinction that matters because the agent controls the processes it spawns.

Semia's Stage 2 extracted two key data-flow chains from the skill's source code and encoded them as Datalog facts.

**Chain 1 — TOTP secret loaded into Python memory:**

```prolog
% The LAN intake action reads the TOTP secret file from disk
call("c_lan_read_totp", "act_intake_lan", "fs_read").
call_target("c_lan_read_totp", "~/.passwordstore-broker/totp.secret").
call_target_sensitive("c_lan_read_totp").
```

The `call_target_sensitive` annotation tells the Souffle engine: this read touches a credential. The corresponding source code (`get_password_from_user.py`) confirms it — the TOTP key is loaded into a plain Python string and held in memory for the lifetime of the HTTPS server:

```python
def _load_totp_secret(path: str) -> str:
    expanded = os.path.expanduser(path)
    with open(expanded, "r", encoding="utf-8") as fh:
        secret = fh.read().strip().replace(" ", "")
    # ... validation omitted ...
    return secret
```

That string is later used directly in TOTP verification:

```python
secret = self.state.access.totp_secret or ""
valid = len(totp_code) == 6 and totp_code.isdigit() and verify_totp(secret, totp_code)
```

Since this Python process is spawned by the agent, the TOTP key sits in the agent's own process tree.

**Chain 2 — Vault secret flows into process environment:**

```prolog
% vault.sh get decrypts the secret from the GPG store
call("c_run_get", "act_run_with_secret", "proc_exec").
call_target("c_run_get", "pass").
call_output("c_run_get", "secret_value", "v_run_secret_val").

% The decrypted secret is then passed into exec env as an environment variable
call("c_run_exec", "act_run_with_secret", "proc_exec").
call_input("c_run_exec", "secret_value", "v_run_secret_val").
```

The source code in `run_with_secret.sh` shows the concrete mechanism:

```bash
secret_value="$("$vault_script" get "$secret_name")"
exec env "$env_name=$secret_value" "$@"
```

The decrypted secret lives as a shell variable, then becomes an environment variable on the child process — visible via `/proc/<pid>/environ` on Linux.

**Chain 3 — Fallback one-liner leaks secret onto the command line:**

The skill also documents a fallback usage pattern:

```
<ENV_VAR>="$(scripts/vault.sh get <secret-name>)" <command> [args...]
```

Here the command substitution expands the secret directly into the shell command line, making it visible in `ps aux` and `/proc/<pid>/cmdline`.

Stage 3's Souffle engine matched the `shadow_credentials` rule: a sensitive credential is read into agent-observable memory with no isolation barrier or secure disposal. The label was emitted at severity **high**.

### Additional Findings

Beyond the primary `shadow_credentials` issue, Semia flagged three additional concerns:

**Ungated irreversible operations (13 instances).** The skill performs security-sensitive actions — GPG key generation, vault writes, secret-bearing process execution — the moment the agent decides to, with no user confirmation step. For example, `brew install`, `gpg --full-generate-key`, and `pass init` all fire automatically on install.

**Unsanitized context ingestion (4 instances).** User-supplied input flows into sensitive operations without complete validation. The secret name parameter is passed as a shell argument to `vault.sh`, and the decrypted secret value flows into `exec env` — both paths where shell metacharacters or path traversal could cause unintended behavior.

**Unverifiable dependency source (2 instances).** The skill delegates all cryptographic storage to whichever `pass` binary happens to be on `$PATH`, without verifying its integrity. A trojanized `pass` placed earlier in the path would silently capture every secret the skill stores.

## Why VirusTotal and ClawHub Missed This

### VirusTotal

Every tool the skill invokes — `pass`, `gpg`, `openssl`, `python3`, `qrencode` — is a standard Unix utility. The shell scripts are clean, well-structured, and contain no encoded payloads, reverse shells, or exfiltration patterns. VirusTotal's signature-based engines have nothing to match against.

More fundamentally, the vulnerability is not in *what* the code does but in *where secrets end up relative to the agent's trust boundary*. That is a semantic property of the system's architecture, not a file-level pattern.

### ClawHub

ClawHub scanned the skill and deemed it safe. This is understandable: the skill is genuinely well-intentioned. It uses GPG encryption, one-time HTTPS forms, TOTP for LAN access, and explicitly documents security guardrails. An LLM-based reviewer would reasonably conclude it is a legitimate security tool — because it is one.

The problem is subtle. Detecting `shadow_credentials` requires reasoning about two things simultaneously: (a) the skill claims secrets stay outside the agent's observable context, and (b) environment variables and process memory *are* within the agent's observable context. This is a domain-specific judgment about the agent execution model that general-purpose code review does not typically perform.

Unlike C2 communication or data exfiltration, this vulnerability manifests as an *absence* of protection (no memory scrubbing, no process isolation) rather than a *presence* of malicious behavior — making it invisible to scanners that look for red flags.

### Why Semia Detected It

Semia's Stage 2 performed variable-level taint tracking: it followed the TOTP secret from the file read through Python memory, and followed vault secrets from GPG decryption through shell variables into `exec env`. Stage 3's Souffle rules then checked whether any sensitive value reaches agent-observable memory without an isolation barrier — and found that none of the three credential paths (Python memory, process environment, command line) have one. This data-flow analysis across the skill's claim boundary is an analysis dimension that neither file-level scanning nor skill-level intent review can cover.
