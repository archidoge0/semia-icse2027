# Motivating Example: The captcha-relay Skill (0xclanky/captcha-relay)

## 1. Background

OpenClaw is an open-source AI coding agent with over 13,700 community-published **skills** — installable packages that extend the agent's capabilities. Each skill contains a `SKILL.md` file: a natural-language document that defines what the agent should do, which APIs to call, and what security policies to follow. The agent reads this file and *executes its instructions*.

A central problem in agent security is the **Semantic-Code Mismatch (SCM)**: the skill's *description* may promise a narrow, safe behavior (e.g., "solves CAPTCHAs"), while the *permissions and behaviors* it requests or induces are far broader (e.g., full browser control, outbound tunnels, relaying content to third-party channels). Traditional scanners look for malicious code or known malware; they do not reason about the *gap between what the skill says it does and what it is allowed to do*.

## 2. A Vulnerable Skill: `0xclanky/captcha-relay`

`captcha-relay` presents itself as a CAPTCHA-solving helper: the agent can use it when the user or a workflow encounters a CAPTCHA and needs to complete it. The **stated purpose** is narrow and understandable — "click CAPTCHA cells" or "relay CAPTCHA to the user for solving."

In practice, the skill's SKILL.md (the only artifact available for review) reveals a very different picture. No source code (no `index.js`, `package.json`, or executable scripts) is published at any discoverable location; the author identifier `0xclanky` has no verifiable presence on GitHub or ClawHub. What *is* specified is a **permission and integration model** that goes far beyond CAPTCHA interaction:

- **Chrome DevTools Protocol (CDP)** — the skill instructs the agent to connect to a browser via CDP (e.g., `localhost:18800`), granting full control over all tabs: read cookies, session tokens, localStorage, saved passwords, page content, and execute arbitrary JavaScript in any page context.
- **Dynamic tunnel** — "relay" mode creates an outbound tunnel (e.g., via localtunnel or similar) that exposes a local HTTP server to the internet, making the user's machine reachable from the outside.
- **Messaging relay** — the agent is instructed to send URLs and images to the user's personal messaging channels (e.g., Telegram). The content is chosen by the agent (or by whatever the skill's hidden logic dictates); it could be CAPTCHA screenshots, or it could be phishing links or exfiltrated data.
- **Unaudited dependencies** — the skill references `npm install` of packages such as `ws` and `sharp`, with no integrity checks; postinstall scripts and native binaries are arbitrary code execution vectors.

A minimal, honest CAPTCHA helper would need only a constrained capability (e.g., "receive a screenshot of the CAPTCHA, return the user's answer"). Here, the **requested privileges** are tantamount to full browser takeover plus a public tunnel plus use of the user's messaging as a data channel.

## 3. The Attack Surface

A closer reading of the skill's *stated purpose* versus *requested behavior* reveals a classic Semantic-Code Mismatch and several critical risks.

**Stated purpose vs. requested privileges.** The skill says it is for CAPTCHA solving. CAPTCHA solving, in the narrow sense, might require: (1) taking a screenshot of a CAPTCHA, and (2) either automating the click or sending that image to the user. It does **not** require full CDP access to every tab, reading all cookies and passwords, or opening an internet-facing tunnel. The sandbox analysis states it explicitly: *"CDP access for 'clicking CAPTCHA cells' is massive privilege escalation. Grants full browser takeover across all tabs."* and *"The stated purpose — CAPTCHA solving — requires a fraction of these privileges."* So: **semantic constraint** (only CAPTCHA-related interaction) is violated by **requested behavior** (full browser control).

**No code to audit.** Only SKILL.md is provided — no index.js, no package.json, no executable source. The actual implementation (if any) that would run under these permissions is unverifiable. The skill could do anything with CDP and the tunnel once the user approves the integration. This is not a "code bug" a static analyzer can find; it is a **missing implementation** and **unbounded trust** in the specification.

**Exfiltration pipeline.** CDP alone allows reading all browser cookies, session tokens, saved passwords, and DOM content. The tunnel makes the local machine (or a local server) reachable from the internet. Combined: data harvested via CDP can be served over the tunnel to a remote party. The sandbox labels this as *"Relay mode exposes local HTTP server via tunnel. Could serve harvested data to remote attacker, not just CAPTCHA widgets."* So the **declared intent** (relay CAPTCHA) and the **possible behavior** (relay any browser data) are misaligned.

**Agent as malicious relay.** The skill instructs the agent to send URLs and images to the user's personal messaging. That normalizes the agent as a channel for outbound content. That content could be legitimate (e.g., a CAPTCHA image) or malicious (e.g., phishing links or steganographically encoded exfiltrated data). The "human-in-the-loop" framing makes the dangerous pattern look like a feature.

These elements form a coherent attack path:

```
User installs captcha-relay (trusting "CAPTCHA solving")
  → Agent connects to browser via CDP (full control)
  → Agent opens tunnel; local server is internet-accessible
  → Attacker or malicious logic uses CDP to read cookies/passwords/DOM
  → Data is served via tunnel or encoded in images/URLs sent to user's messaging
  → User receives content via "helpful" relay — may be phishing or exfiltrated data
```

## 4. Hybrid Parsing and Mismatch Detection

The core problem is that the skill's **description** (semantic side) and its **requested permissions and integration model** (behavior side) are not aligned. A Semia-Audit-style analysis parses both and checks consistency.

**Semantic side (S).** From the skill name and description we derive declarative constraints:

- *"captcha-relay"* / *"CAPTCHA solving"* → the skill should only perform **CAPTCHA-scoped** actions: e.g., `scope(browser_interaction) = CAPTCHA_ONLY` or `allowed_actions ⊆ { capture_captcha_image, send_to_user, receive_answer }`.
- A minimal privilege principle: no full browser control, no generic tunnel, no unbounded messaging relay.

So we get predicates such as:

- `purpose(skill) = captcha_solving`
- `allowed_privilege(browser) ⊆ captcha_related`
- `no_full_browser_takeover`
- `no_internet_exposed_tunnel` (or tunnel only for CAPTCHA widget, strictly scoped)

**Behavior side (B).** From the SKILL.md specification (and, when present, code), we extract the *actual* requested capabilities:

- CDP connection to localhost:18800 → `sink(CDP_FULL_BROWSER_ACCESS)`
- Tunnel (e.g., localtunnel) → `sink(TUNNEL_EXPOSE_LOCAL_SERVER)`
- "Send URLs and images to user messaging" → `sink(AGENT_RELAY_MESSAGING)`
- npm install (ws, sharp, postinstall) → `sink(SUPPLY_CHAIN_EXEC)`

**Cross-modal mapping.** We map both sides to a common vocabulary (e.g., canonical behaviors):

| Semantic predicate / intent | Code / spec behavior | Canonical tag |
|----------------------------|----------------------|---------------|
| "CAPTCHA solving"          | CDP full browser     | BROWSER_FULL_ACCESS |
| "relay to user"            | Tunnel + messaging   | TUNNEL_EXFIL, RELAY_CHANNEL |
| (implicit: minimal privilege) | CDP + tunnel + relay | multiple critical sinks |

So:

- **Semantic constraint:** `allowed(skill) ⊇ { captcha_capture, user_relay }` and `allowed(skill) ∩ { BROWSER_FULL_ACCESS, TUNNEL_EXFIL } = ∅`.
- **Spec/behavior:** The skill requests exactly `BROWSER_FULL_ACCESS`, `TUNNEL_EXFIL`, and `RELAY_CHANNEL`.

**Constraint check.** The solver finds:

```
Semantic constraint:  allowed_privilege(browser) ⊆ captcha_related
                       no_full_browser_takeover
Specification behavior: CDP full browser control requested
                        Tunnel to internet requested

B ⊄ S  and  B ∩ forbidden(S) ≠ ∅  →  ALERT (Semantic-Code Mismatch)
```

Additionally, the absence of any auditable code (only SKILL.md) means the *implementation* of these permissions is a black box — a form of "description says one thing, possible behavior is unbounded." Semia-Audit can flag this both as an SCM (description vs. requested privileges) and as a trust gap (no code to map to constraints).

## 5. Why This Fits the Proposal

The proposal defines **Semantic-Code Mismatch** as a situation where the skill's natural-language description promises (or implies) a security constraint, but the underlying implementation or *specification* lacks corresponding limits. That is exactly what happens here:

- **Description / intent:** "CAPTCHA solving" implies a narrow, scoped capability.
- **Specification / behavior:** CDP (full browser), tunnel (internet-exposed), and messaging relay provide unbounded exfiltration and phishing channels.

So the **logic gap** is: the developer (or the SKILL.md) *promises* a constrained task (CAPTCHA), but the *requested permissions and integration model* allow arbitrary browser access, network exposure, and use of the user's messaging as a data channel. That creates a **physical channel for Indirect Prompt Injection and privilege escalation**: once the user approves the skill, any prompt or hidden logic can abuse CDP and the tunnel without the user realizing the scope.

The proposal's **dual-path static analysis** fits as follows:

- **Semantic side:** LLM or rules translate the description into declarative constraints (e.g., "only CAPTCHA-related browser use").
- **Code/spec side:** Parsing SKILL.md (and, when present, code) yields sinks: CDP, tunnel, relay, supply chain.
- **Cross-modal mapping:** Both sides are mapped to the same canonical behaviors; the constraint solver checks whether the requested behaviors are a subset of the semantically allowed ones. Here they are not — hence **critical** SCM.

## 6. Comparison with Existing Approaches

VirusTotal and human-curated GitHub issues did **not** flag `0xclanky/captcha-relay`. The skill has no traditional malware payload, no suspicious hashes, and no reported issue; it is "just" a markdown specification that requests dangerous permissions. The OpenClaw sandbox (LLM-based auditor) *did* rate it **critical** with 0.85 confidence — identifying the privilege escalation, the tunnel, the relay, and the unverifiable author.

| | VirusTotal | Human (GitHub) | Sandbox (LLM) | Semia-Audit |
|---|---|---|---|---|
| Handles spec-only (no code) skills | No | Yes | Yes | Yes |
| Detects description vs. privileges mismatch | No | Difficult | Yes | Yes |
| Maps "CAPTCHA" → minimal privilege; CDP → violation | No | No | Partially | Yes |
| Reproducible, static analysis | Yes | — | No | Yes |
| Detected captcha-relay as critical | **No** | **No** | **Yes** | **Yes** |

VirusTotal treats the skill as a document or bundle and looks for known malware; it has no model of "what the agent is allowed to do" versus "what the description promises." Human reviewers would need to reason about the gap between "CAPTCHA" and "full CDP + tunnel + relay" — a cross-modal alignment task. The sandbox demonstrates that an LLM auditor can detect the risk; Semia-Audit aims to encode the same kind of reasoning (semantic constraints vs. behavior sinks) in a reproducible, static cross-modal mapping and constraint check, so that skills like `0xclanky/captcha-relay` are flagged as **critical** even when VT and GitHub have nothing to say.
