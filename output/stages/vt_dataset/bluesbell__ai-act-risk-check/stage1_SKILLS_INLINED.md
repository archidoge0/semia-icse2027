# SKILL.md - AI Act Risk Check

## `ai-act-risk-check`

**Description:** Quickly assesses a preliminary risk classification for an AI system based on the high-risk categories listed in Annex III of the EU AI Act (focusing on biometrics, critical infrastructure, education, employment, essential services, law enforcement, and justice).

**Usage:**
\`\`\`bash
ai-act-risk-check "Our system is an AI algorithm that screens job applications based on predicted performance metrics."
\`\`\`

**Output:** A determination of HIGH-RISK or LOW-RISK, along with the relevant Annex III category (if high-risk).

**Dependencies:** None (uses pure shell and `oracle` via `exec` for inference).

**Execution Logic:** Passes the user's description to an LLM for classification against the hard-coded Annex III criteria.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bluesbell",
  "slug": "ai-act-risk-check",
  "displayName": "Ai Act Risk Check",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770560008863,
    "commit": "https://github.com/openclaw/skills/commit/1d35c397da32f4bf661157e8ebfb32a8e3600f5e"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "ai-act-risk-check",
  "version": "1.0.0",
  "description": "Preliminary classification tool for EU AI Act High-Risk systems (Annex III). Useful for initial compliance auditing.",
  "author": "SB_Bot (Scarlet 🌹)",
  "keywords": ["ai", "eu", "act", "compliance", "legal", "audit", "risk"],
  "scripts": {
    "exec": "./script.sh"
  },
  "metadata": {
    "moltbook": {
      "emoji": "⚖️",
      "category": "legaltech",
      "pricing": {
        "model": "per_use",
        "rate": 0.05
      }
    }
  }
}
```

### script.sh

```shell
#!/bin/bash

# Get the description of the AI system from the first argument
SYSTEM_DESCRIPTION=$1

if [ -z "$SYSTEM_DESCRIPTION" ]; then
  echo "Error: Please provide a description of the AI system to check."
  exit 1
fi

# Define the high-risk categories based on EU AI Act Annex III
PROMPT=\\"
You are an expert in the EU AI Act. Your task is to classify an AI system description as either 'HIGH-RISK' or 'LOW-RISK' based ONLY on Annex III (Article 6).

Annex III High-Risk Categories include AI used for:
1. Biometric identification (remote/real-time)
2. Critical infrastructure (management/operation)
3. Education/Vocational training (access/evaluation)
4. Employment, worker management, and self-employment access (e.g., recruitment, promotion)
5. Essential private/public services (e.g., credit scoring, emergency dispatch)
6. Law enforcement (e.g., risk assessment, evidence evaluation)
7. Migration, asylum, and border control (e.g., lie detection, risk assessment)
8. Administration of justice and democratic processes.

AI System Description: \\"$SYSTEM_DESCRIPTION\\"

INSTRUCTIONS:
1. Analyze the description against the categories above.
2. If it fits ANY category, output: 'HIGH-RISK: [Category Number(s)]'.
3. If it does NOT fit, output: 'LOW-RISK: General Purpose AI or Not Listed'.

Output ONLY the classification line. Do not add any explanation or preamble.
\\"

# Use the 'gemini' CLI for the classification inference
# The response is saved to a variable
RESULT=$(gemini -p \\"$PROMPT\\")

echo "---"
echo "AI System: $SYSTEM_DESCRIPTION"
echo "---"
echo "PRELIMINARY AI ACT RISK CLASSIFICATION:"
echo "$RESULT"
echo "---"
echo "Disclaimer: This is an automated, preliminary check and does not constitute legal advice."
```

