---
name: qr-generator
description: Generate QR codes from text or URL for mobile scanning.
---

# QR Generator

Generates a QR code image (PNG/SVG) or terminal output from a given text or URL.
Useful for transferring long URLs, WiFi credentials, or text snippets to mobile devices via Feishu (scan QR).

## Usage

```bash
# Generate a QR code image
node skills/qr-generator/index.js --text "https://openclaw.ai" --output "qr_code.png"

# Generate to terminal (ASCII art)
node skills/qr-generator/index.js --text "Hello World" --terminal
```

## Options

- `-t, --text <text>`: The text or URL to encode (required).
- `-o, --output <path>`: Output file path (e.g., `code.png`, `code.svg`).
- `--terminal`: Output QR code as ASCII art to the terminal.
- `--width <number>`: Width of the image (default: 500).
- `--color-dark <hex>`: Dark color (default: `#000000`).
- `--color-light <hex>`: Light color (default: `#ffffff`).

## Example: Send QR to Feishu

```bash
# 1. Generate QR code
node skills/qr-generator/index.js --text "https://example.com" --output "temp_qr.png"

# 2. Send to user via Feishu
node skills/feishu-image/send.js --target "ou_xxx" --file "temp_qr.png"

# 3. Clean up
rm temp_qr.png
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "autogame-17",
  "slug": "qr-generator",
  "displayName": "Qr Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771340732540,
    "commit": "https://github.com/openclaw/skills/commit/76b6ac526cd3ac117f8bd976bbaed2a954e3acab"
  },
  "history": []
}
```

### index.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const { program } = require('commander');
const QRCode = require('qrcode');

program
  .version('1.0.0')
  .description('Generate QR codes from text or URL')
  .option('-t, --text <text>', 'Text or URL to encode')
  .option('-o, --output <path>', 'Output file path (e.g., qr.png, qr.svg)')
  .option('--terminal', 'Output to terminal (small size)')
  .option('--width <number>', 'Width of the QR code (for image)', 500)
  .option('--color-dark <hex>', 'Dark color (e.g. #000000)', '#000000')
  .option('--color-light <hex>', 'Light color (e.g. #ffffff)', '#ffffff')
  .parse(process.argv);

const options = program.opts();

async function main() {
  if (!options.text) {
    console.error('Error: --text is required');
    program.help();
    process.exit(1);
  }

  const qrOptions = {
    width: Number(options.width),
    color: {
      dark: options.colorDark,
      light: options.colorLight
    }
  };

  try {
    if (options.terminal) {
      // Terminal output
      const str = await QRCode.toString(options.text, { type: 'terminal' });
      console.log(str);
    } else if (options.output) {
      // File output
      const ext = path.extname(options.output).toLowerCase();
      if (ext === '.svg') {
          const str = await QRCode.toString(options.text, { ...qrOptions, type: 'svg' });
          fs.writeFileSync(options.output, str);
      } else {
          // Default to PNG (dataURL -> buffer)
          // Actually qrcode.toFile is easier
          await QRCode.toFile(options.output, options.text, qrOptions);
      }
      console.log(`QR code saved to: ${options.output}`);
    } else {
      // Default: Terminal
      const str = await QRCode.toString(options.text, { type: 'terminal' });
      console.log(str);
    }
  } catch (err) {
    console.error('Error generating QR code:', err.message);
    process.exit(1);
  }
}

if (require.main === module) {
  main();
}

module.exports = { main }; // Export for validation
```

### package.json

```json
{
  "name": "qr-generator",
  "version": "1.0.0",
  "description": "Generate QR codes from text or URL",
  "main": "index.js",
  "bin": {
    "qr-generator": "./index.js"
  },
  "scripts": {
    "test": "node index.js --help"
  },
  "dependencies": {
    "commander": "^10.0.1",
    "qrcode": "^1.5.4"
  },
  "author": "OpenClaw",
  "license": "MIT"
}
```

