---
name: volcengine-security-kms
description: Key lifecycle management with Volcengine KMS. Use when users need key creation, rotation policies, encryption/decryption workflows, or key permission troubleshooting.
---

# volcengine-security-kms

Operate KMS keys with lifecycle awareness and least-privilege access checks.

## Execution Checklist

1. Confirm key purpose, algorithm, and usage scope.
2. Create or select key and validate policy bindings.
3. Execute encrypt/decrypt/sign task.
4. Return key metadata, operation result, and audit hints.

## Safety Rules

- Never expose plaintext secrets in logs.
- Rotate keys according to policy windows.
- Validate caller permissions before key operations.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine KMS documentation and API reference
- Volcengine IAM permission model for key operations


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-security-kms",
  "displayName": "Volcengine Security Kms",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769478417,
    "commit": "https://github.com/openclaw/skills/commit/51ac54d13acb41fce207dc75826be40dee295df5"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine KMS Security"
  short_description: "Manage key lifecycle and crypto workflows"
  default_prompt: "Use $volcengine-security-kms to handle this key management request."
```

