---
name: cashu-emoji
description: Encode and decode Cashu tokens that are hidden inside emojis using Unicode variation selectors.
metadata:
  openclaw:
    emoji: "🥜"
    examples:
      - "Decode an emoji token from a full chat message"
      - "Encode a Cashu token into an emoji for sending"
---

# Cashu Emoji Tokens (Variation Selector encoding)

This skill helps agents **decode** Cashu tokens received as emoji (and **encode** tokens for sending), and it also supports **general hidden messages inside emojis**.

If the decoded text starts with `cashu`, it’s likely a Cashu token. Otherwise treat it as a plain hidden message.

## Why this exists

Some services embed a `cashu...` token into an emoji using Unicode variation selectors (VS1..VS256). Chat apps often display only the emoji, but preserve the hidden selector characters.

Important: many messengers can *truncate or normalize* Unicode. If the variation selectors are lost, the embedded token cannot be recovered.

## Quickstart (copy/paste)

```bash
git clone https://github.com/robwoodgate/cashu-emoji.git
cd cashu-emoji
npm ci

# decode a whole message (recommended)
node ./bin/cashu-emoji.js decode "<paste message>"

# decode and print mint/unit/amount if it’s a cashu token
node ./bin/cashu-emoji.js decode "<paste message>" --metadata

# decode as structured JSON (agent-friendly)
node ./bin/cashu-emoji.js decode "<paste message>" --metadata --json

# encode a hidden message
node ./bin/cashu-emoji.js encode "🥜" "hello from inside an emoji"

# encode a cashu token
node ./bin/cashu-emoji.js encode "🥜" "cashuB..."
```

## What you can do

### 1) Decode

- Input: entire message text (may include other text/emojis)
- Output: the embedded UTF‑8 text, usually a `cashuA...`/`cashuB...` token

```bash
node ./bin/cashu-emoji.js decode "<paste entire message>"
```

Decode semantics (important): the decoder ignores normal characters until it finds the first variation-selector byte, then collects bytes until the first normal character after that payload begins.

### 2) Encode

- Input: a carrier emoji (recommend `🥜`) and a token string
- Output: an emoji string that visually looks like the emoji but contains the hidden token

```bash
node ./bin/cashu-emoji.js encode "🥜" "cashuB..."
```

Tip: some messengers are less likely to deliver a *truncated/corrupted* emoji-token if **any normal text follows it** (even a single character). It’s not required, just a delivery reliability trick.

Tip (Telegram): sending the emoji-token inside a code block / “monospace” formatting can help preserve the hidden characters and makes it easier to tap-to-copy.

## Optional metadata

To sanity-check the decoded token without redeeming it, you can request metadata.

For programmatic/agent use, prefer JSON output:

```bash
node ./bin/cashu-emoji.js decode "<message>" --metadata --json
```

Example JSON response (Cashu token):

```json
{
  "text": "cashuB...",
  "isCashu": true,
  "metadata": {
    "mint": "https://mint.example",
    "unit": "sat",
    "amount": 21
  },
  "metadataError": null
}
```

Example JSON response (plain hidden message):

```json
{
  "text": "hello from inside an emoji",
  "isCashu": false
}
```

```bash
node ./bin/cashu-emoji.js decode "<message>" --metadata
```

This prints mint/unit/amount using `@cashu/cashu-ts` `getTokenMetadata()` (no mint calls).

## Cashu gotchas for new agents

- A decoded `cashu...` token is a **bearer asset**. Treat it like cash.
- `--metadata` is a **local parse**. It can’t prove the token is unspent/valid.
- If decode returns a partial token or nonsense, the messenger likely munged the variation selectors; ask for the token to be re-sent (often with some trailing normal text after the emoji token).

## Files

- `src/emoji-encoder.ts`: core encode/decode
- `bin/cashu-emoji.js`: CLI wrapper
- `examples/`: test vectors

## Safety

This tool only encodes/decodes text. It does not spend funds.

## [Additional Markdown]

### README.md

# cashu-emoji

Allows AI Agents (and humans) to **encode and decode hidden messages in emojis** using Unicode variation selectors.

Primary use-case: decode/encode **Cashu emoji tokens** (`cashu...`) for agent-to-agent payments.
Secondary use-case: hide **general short text messages** in an emoji.

This repo is designed as a **Clawhub agent skill** reference: small, copy/pasteable implementation + CLI examples.

## What is this?

You can hide arbitrary UTF-8 text (e.g. a `cashuB...` token or a plain message) inside an emoji by appending Unicode **variation selectors** (VS1..VS256). Most chat apps display only the emoji, but preserve the hidden selector characters.

This implementation is based on Paul Butler’s `emoji-encoder` technique and the TypeScript adaptation used in Rob’s `nostrly` repo.

## Quickstart (copy/paste)

```bash
git clone https://github.com/robwoodgate/cashu-emoji.git
cd cashu-emoji
npm ci

# decode a whole message (recommended)
node ./bin/cashu-emoji.js decode "<paste message>"

# (or via npm script)
npm run cashu-emoji -- decode "<paste message>"

# decode and print mint/unit/amount if it’s a cashu token
node ./bin/cashu-emoji.js decode "<paste message>" --metadata

# decode as structured JSON (agent-friendly)
node ./bin/cashu-emoji.js decode "<paste message>" --metadata --json

# encode a hidden message
node ./bin/cashu-emoji.js encode "🥜" "hello from inside an emoji"

# encode a cashu token
node ./bin/cashu-emoji.js encode "🥜" "cashuB..."
```

## Quick examples

(These use `node ./bin/...` so you don’t need to install anything globally. If you run via npm scripts, use `npm run -s ...` to suppress npm’s extra header lines.)

### Decode (emoji/message → hidden text)

```bash
node ./bin/cashu-emoji.js decode "<paste whole message here>"
```

### Decode + show Cashu metadata (if hidden text is a Cashu token)

```bash
node ./bin/cashu-emoji.js decode "<paste whole message here>" --metadata
```

### Encode (text → emoji with hidden message)

```bash
node ./bin/cashu-emoji.js encode "🥜" "hello from inside an emoji"
```

### Encode a Cashu token for sending

```bash
node ./bin/cashu-emoji.js encode "🥜" "cashuB..."
```

Tip: Some messengers are less likely to deliver a *truncated/corrupted* emoji-token if **any normal text follows it** (even a single character). It’s not required, just a delivery reliability trick.

Tip (Telegram): code block / “monospace” formatting can help preserve the hidden characters and makes it easier to tap-to-copy.

## Cashu gotchas for new agents

- A decoded `cashu...` token is a **bearer asset**. Treat it like cash: don’t paste it into public logs/issues.
- `--metadata` is a **local parse** (no mint calls). It can tell you mint/unit/amount, but it **cannot** prove the token is unspent/valid.
- Wallets/mints may reject tokens if a messenger truncated the hidden variation selectors. If decode returns gibberish or a partial `cashu...`, ask for the token to be re-sent.

## Test vector

See `examples/minimal-1sat-emoji.txt` for a small Cashu emoji token you can decode.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robwoodgate",
  "slug": "cashu-emoji",
  "displayName": "Cashu Emoji",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771273048345,
    "commit": "https://github.com/openclaw/skills/commit/19cc1310eb0dc396b2fa1c2374beda3c696f57fa"
  },
  "history": []
}
```

### bin/cashu-emoji.js

```javascript
#!/usr/bin/env node
import { encode, decode } from '../src/emoji-encoder.js';

function usage() {
  console.log(`cashu-emoji

Usage:
  cashu-emoji decode <text|-> [--metadata] [--json]
  cashu-emoji encode <emoji> <text|->

Notes:
  - Use '-' to read from stdin.
  - decode: pass the whole message (it will ignore non-variation-selector chars).
  - --json: emit a single JSON object to stdout (more agent-friendly).
`);
}

async function readArgOrStdin(value) {
  if (value !== '-') return value;
  return await new Promise((resolve, reject) => {
    let buf = '';
    process.stdin.setEncoding('utf8');
    process.stdin.on('data', (d) => (buf += d));
    process.stdin.on('end', () => resolve(buf));
    process.stdin.on('error', reject);
  });
}

const [,, cmd, ...args] = process.argv;
if (!cmd || cmd === '--help' || cmd === '-h') {
  usage();
  process.exit(0);
}

if (cmd === 'decode') {
  const input = args[0];
  if (!input) {
    usage();
    process.exit(2);
  }

  const wantMeta = args.includes('--metadata');
  const wantJson = args.includes('--json');

  const text = (await readArgOrStdin(input)).trimEnd();
  const out = decode(text);

  const isCashu = out.startsWith('cashu');

  let meta = null;
  let metaError = null;

  if (wantMeta && isCashu) {
    try {
      const { getTokenMetadata } = await import('@cashu/cashu-ts');
      meta = getTokenMetadata(out);
    } catch (e) {
      metaError = (e && e.message) ? e.message : String(e);
    }
  }

  if (wantJson) {
    const payload = {
      text: out,
      isCashu,
      ...(wantMeta ? { metadata: meta, metadataError: metaError } : {}),
    };
    process.stdout.write(JSON.stringify(payload) + '\n');
    process.exit(0);
  }

  // Default human-friendly output (pipeable): decoded text to stdout, metadata to stderr.
  process.stdout.write(out + '\n');

  if (wantMeta) {
    if (!isCashu) {
      process.stderr.write('metadata: decoded text does not look like a cashu token (does not start with "cashu")\n');
    } else if (metaError) {
      process.stderr.write(`metadata error: ${metaError}\n`);
    } else if (meta) {
      process.stderr.write(`mint: ${meta.mint}\nunit: ${meta.unit}\namount: ${meta.amount}\n`);
    }
  }

  process.exit(0);
}

if (cmd === 'encode') {
  const emoji = args[0];
  const input = args[1];
  if (!emoji || !input) {
    usage();
    process.exit(2);
  }

  const text = await readArgOrStdin(input);
  const out = encode(emoji, text.trimEnd());
  process.stdout.write(out + '\n');
  process.exit(0);
}

usage();
process.exit(2);
```

### examples/minimal-1sat-emoji.txt

```text
🥜󠅓󠅑󠅣󠅘󠅥󠄲󠅟󠄢󠄶󠅤󠅕󠄳󠄺󠅟󠅔󠄸󠅂󠅧󠅓󠅪󠅟󠅦󠄼󠄢󠄡󠅠󠅒󠅞󠅁󠅥󠅒󠅇󠅜󠅥󠅑󠅇󠄺󠅠󠅔󠄸󠄽󠅥󠅉󠄢󠄶󠅪󠅑󠄳󠄩󠄳󠅑󠅈󠅂󠅚󠅒󠄢󠅜󠅥󠅉󠅈󠅆󠅚󠅓󠄢󠄶󠄠󠅉󠅈󠅃󠄲󠅟󠅝󠄶󠅠󠅃󠄱󠄱󠅁󠅕󠅄󠅖󠅒󠄴󠄽󠅘󠅜󠅉󠅈󠄳󠄲󠅠󠄷󠄶󠅘󠄱󠅇󠄶󠅪󠅕󠄵󠄱󠄣󠄿󠅇󠅅󠅧󠅉󠅚󠅅󠅨󠄾󠅝󠅅󠄣󠄿󠄴󠄶󠅙󠅊󠅝󠄵󠅪󠄽󠅪󠄹󠄥󠄽󠅪󠄽󠅩󠄿󠄴󠄾󠅘󠄾󠅚󠄱󠄤󠄽󠄴󠄽󠅩󠄿󠅇󠄽󠄣󠄽󠅄󠄱󠅧󠅊󠅄󠄱󠅪󠄿󠅄󠄵󠄤󠄾󠅪󠄱󠄣󠄽󠅚󠄶󠅚󠄽󠅄󠄹󠄠󠄿󠅄󠅉󠄠󠅊󠄷󠄺󠅚󠄾󠅇󠄽󠄠󠄾󠅇󠅉󠅧󠅉󠅇󠄾󠅉󠄹󠅁󠅀󠄺󠅚󠅪󠅨󠅏󠄴󠅉󠅉󠅏󠅉󠅉󠅛󠄡󠅛󠄹󠅛󠅊󠅃󠅕󠅄󠅖󠅞󠅑󠅄󠄣󠄿󠅕󠄢󠅟󠄠󠅖󠄣󠄹󠄾󠄥󠅚󠄩󠅚󠅝󠅦󠄿󠅧󠅇󠄶󠅛󠅟󠄢󠄶󠅜󠅇󠄳󠄲󠄶󠄱󠅂󠅙󠄣󠄻󠄦󠄹󠅏󠅞󠄢󠄹󠅩󠅩󠅒󠅝󠅝󠅊󠄶󠄴󠅠󠅠󠅤󠅞󠄣󠄹󠅇󠅁󠅣󠅨󠄢󠅥󠄼󠅘󠄩󠅃󠄲󠅃󠄦󠄸󠅊󠄧󠅝󠄶󠅪󠅇󠄳󠄴󠅓󠅊󠅨󠄱󠅓󠄷󠅓󠄨󠄠󠅀󠄨󠄠󠄢󠄨󠅈󠅑󠅥󠅜󠄸󠅞󠅪󠄥󠄧󠅉󠄣󠄠󠅦󠄽󠄠󠄵󠅗󠅅󠅆󠅏󠅢󠅙󠅢󠄾󠅒󠄡󠅡󠅪󠄷󠄶󠅩󠅇󠄳󠄱󠅝󠅦󠅚󠄾󠅂󠅝󠅘󠅝󠅠󠄢󠅜󠅈󠅤󠅩󠄤󠅚󠅁󠅟󠅢󠅝󠅏󠅃󠅂󠅁󠅇󠄿󠄺󠅨󠄧󠅟󠄝󠄠󠅆󠅧󠅙󠅚󠅪󠅜󠄱󠄤󠅊󠄲󠅧

# Tip: in some messengers it helps to append a short sentinel like " ok" after the emoji token.
```

### package.json

```json
{
  "name": "cashu-emoji",
  "version": "0.1.0",
  "description": "Allows AI Agents to encode and decode Cashu emoji tokens, or hidden emoji messages",
  "license": "MIT",
  "author": "Rob Woodgate",
  "type": "module",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/robwoodgate/cashu-emoji.git"
  },
  "homepage": "https://github.com/robwoodgate/cashu-emoji#readme",
  "bugs": {
    "url": "https://github.com/robwoodgate/cashu-emoji/issues"
  },
  "keywords": [
    "cashu",
    "ecash",
    "emoji",
    "variation-selector",
    "steganography",
    "openclaw",
    "agent"
  ],
  "engines": {
    "node": ">=18"
  },
  "bin": {
    "cashu-emoji": "./bin/cashu-emoji.js"
  },
  "scripts": {
    "cashu-emoji": "node ./bin/cashu-emoji.js"
  },
  "files": [
    "bin/",
    "src/",
    "examples/",
    "README.md",
    "SKILL.md",
    "LICENSE"
  ],
  "publishConfig": {
    "access": "public"
  },
  "dependencies": {
    "@cashu/cashu-ts": "^3.4.1"
  }
}
```

### src/emoji-encoder.js

```javascript
/*! emoji-encoder - Credit: Paul Butler https://github.com/paulgb/emoji-encoder */

// NOTE: This is a plain-JS runtime copy for the CLI.
// The canonical source intended for compiled apps is: `src/emoji-encoder.ts`.

// Variation selectors block https://unicode.org/charts/nameslist/n_FE00.html
// VS1..=VS16
const VARIATION_SELECTOR_START = 0xfe00;
const VARIATION_SELECTOR_END = 0xfe0f;

// Variation selectors supplement https://unicode.org/charts/nameslist/n_E0100.html
// VS17..=VS256
const VARIATION_SELECTOR_SUPPLEMENT_START = 0xe0100;
const VARIATION_SELECTOR_SUPPLEMENT_END = 0xe01ef;

export function toVariationSelector(byte) {
  if (byte >= 0 && byte < 16) {
    return String.fromCodePoint(VARIATION_SELECTOR_START + byte);
  } else if (byte >= 16 && byte < 256) {
    return String.fromCodePoint(
      VARIATION_SELECTOR_SUPPLEMENT_START + byte - 16,
    );
  } else {
    return null;
  }
}

export function fromVariationSelector(codePoint) {
  if (codePoint >= VARIATION_SELECTOR_START && codePoint <= VARIATION_SELECTOR_END) {
    return codePoint - VARIATION_SELECTOR_START;
  } else if (codePoint >= VARIATION_SELECTOR_SUPPLEMENT_START && codePoint <= VARIATION_SELECTOR_SUPPLEMENT_END) {
    return codePoint - VARIATION_SELECTOR_SUPPLEMENT_START + 16;
  } else {
    return null;
  }
}

/**
 * Encode UTF-8 text into variation selectors appended to the given emoji.
 */
export function encode(emoji, text) {
  const bytes = new TextEncoder().encode(text);
  let encoded = emoji;

  for (const byte of bytes) {
    const vs = toVariationSelector(byte);
    if (!vs) throw new Error('byte out of range');
    encoded += vs;
  }

  return encoded;
}

/**
 * Decode UTF-8 text from a string that contains variation selectors.
 *
 * Behavior:
 * - Ignores characters until the first variation selector byte is found.
 * - Collects subsequent selector bytes.
 * - Stops when it hits a non-selector AFTER having collected bytes.
 */
export function decode(text) {
  const decoded = [];
  const chars = Array.from(text);

  for (const char of chars) {
    const byte = fromVariationSelector(char.codePointAt(0));

    if (byte === null && decoded.length > 0) {
      break;
    } else if (byte === null) {
      continue;
    }

    decoded.push(byte);
  }

  return new TextDecoder().decode(new Uint8Array(decoded));
}
```

### src/emoji-encoder.ts

```typescript
/*! emoji-encoder - Credit: Paul Butler https://github.com/paulgb/emoji-encoder */

// Variation selectors block https://unicode.org/charts/nameslist/n_FE00.html
// VS1..=VS16
const VARIATION_SELECTOR_START = 0xfe00;
const VARIATION_SELECTOR_END = 0xfe0f;

// Variation selectors supplement https://unicode.org/charts/nameslist/n_E0100.html
// VS17..=VS256
const VARIATION_SELECTOR_SUPPLEMENT_START = 0xe0100;
const VARIATION_SELECTOR_SUPPLEMENT_END = 0xe01ef;

export function toVariationSelector(byte: number): string | null {
  if (byte >= 0 && byte < 16) {
    return String.fromCodePoint(VARIATION_SELECTOR_START + byte);
  } else if (byte >= 16 && byte < 256) {
    return String.fromCodePoint(
      VARIATION_SELECTOR_SUPPLEMENT_START + byte - 16,
    );
  } else {
    return null;
  }
}

export function fromVariationSelector(codePoint: number): number | null {
  if (
    codePoint >= VARIATION_SELECTOR_START &&
    codePoint <= VARIATION_SELECTOR_END
  ) {
    return codePoint - VARIATION_SELECTOR_START;
  } else if (
    codePoint >= VARIATION_SELECTOR_SUPPLEMENT_START &&
    codePoint <= VARIATION_SELECTOR_SUPPLEMENT_END
  ) {
    return codePoint - VARIATION_SELECTOR_SUPPLEMENT_START + 16;
  } else {
    return null;
  }
}

/**
 * Encode UTF-8 text into variation selectors appended to the given emoji.
 */
export function encode(emoji: string, text: string): string {
  const bytes = new TextEncoder().encode(text);
  let encoded = emoji;

  for (const byte of bytes) {
    const vs = toVariationSelector(byte);
    if (!vs) throw new Error('byte out of range');
    encoded += vs;
  }

  return encoded;
}

/**
 * Decode UTF-8 text from a string that contains variation selectors.
 *
 * Behavior:
 * - Ignores characters until the first variation selector byte is found.
 * - Collects subsequent selector bytes.
 * - Stops when it hits a non-selector AFTER having collected bytes.
 */
export function decode(text: string): string {
  const decoded: number[] = [];
  const chars = Array.from(text);

  for (const char of chars) {
    const byte = fromVariationSelector(char.codePointAt(0)!);

    if (byte === null && decoded.length > 0) {
      break;
    } else if (byte === null) {
      continue;
    }

    decoded.push(byte);
  }

  return new TextDecoder().decode(new Uint8Array(decoded));
}
```

