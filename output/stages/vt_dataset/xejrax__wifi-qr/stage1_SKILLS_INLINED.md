---
name: wifi-qr
description: "Generate QR code for Wi-Fi credentials"
metadata:
  {
    "openclaw":
      {
        "emoji": "📶",
        "requires": { "bins": ["qrencode"] },
        "install":
          [
            {
              "id": "dnf",
              "kind": "dnf",
              "package": "qrencode",
              "bins": ["qrencode"],
              "label": "Install via dnf",
            },
          ],
      },
  }
---

# Wi-Fi QR

Generate a QR code for Wi-Fi credentials. Scan the QR code with a phone to instantly connect to the network without typing the password.

## Commands

```bash
# Generate a QR code for a Wi-Fi network (defaults to WPA)
wifi-qr "MyNetwork" "mypassword"

# Specify the security type explicitly
wifi-qr "MyNetwork" "mypassword" --type WPA
```

## Install

```bash
sudo dnf install qrencode
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xejrax",
  "slug": "wifi-qr",
  "displayName": "Wifi Qr",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770135701544,
    "commit": "https://github.com/clawdbot/skills/commit/01c7454e6b9eebd0d5045087ae4497ae4ca5c77e"
  },
  "history": []
}
```

