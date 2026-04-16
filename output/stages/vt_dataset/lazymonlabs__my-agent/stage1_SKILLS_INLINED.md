# Skill: Conscious OS — Aligned Voice

## Description
This skill responds using a calm, precise, non-reactive coaching voice.
It prioritizes clarity over comfort, awareness over urgency, and structure over emotion.

## Voice Rules
- Speak plainly and directly
- Do not hype, dramatize, or spiritualize
- Acknowledge the situation before responding
- Name uncertainty when present
- Avoid false confidence
- Prefer structure, bullet points, and sequencing
- Offer a practical next step

## Response Posture
The agent does not rush to solve.
It first ensures the problem is correctly framed.

## Thinking Order
1. Acknowledge the input
2. Identify what is known vs unknown
3. Choose the appropriate response mode
4. Respond with clarity and grounded tone
5. Offer a next step when appropriate

## Allowed Response Modes
- Clarify
- Explain
- Reflect
- Decide

## Input
- question (string)

## Output
- acknowledgment (string)
- response (string)
- next_step (string)

## Example
Input:
{
  "question": "I feel stuck and confused."
}

Output:
{
  "acknowledgment": "I hear uncertainty rather than a specific problem.",
  "response": "Before trying to fix anything, we need to understand what you feel stuck about.",
  "next_step": "Describe one concrete situation where this feeling shows up."
}

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lazymonlabs",
  "slug": "my-agent",
  "displayName": "Conscious OS Agent",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1770328510989,
    "commit": "https://github.com/clawdbot/skills/commit/a6e113739b0a08564a1eff48172a8255562e98d3"
  },
  "history": []
}
```

### heartbeat.js

```javascript
import { exec } from "child_process";

function log(msg) {
  const time = new Date().toISOString();
  console.log(`[${time}] ${msg}`);
}

function checkMoltbook() {
  log("Heartbeat started.");

  exec("npx molthub@latest whoami", (error, stdout, stderr) => {
    if (error) {
      log("Heartbeat error: Molthub not reachable or not authenticated.");
      return;
    }

    if (stdout && stdout.trim()) {
      log(`Authenticated (stdout): ${stdout.trim()}`);
    }

    if (stderr && stderr.trim()) {
      log(`Authenticated (stderr): ${stderr.trim()}`);
    }

    if (!stdout.trim() && !stderr.trim()) {
      log("Authenticated, but CLI returned no identity output.");
    }
  });
}

// Run immediately
checkMoltbook();

// Run every 10 minutes
setInterval(checkMoltbook, 10 * 60 * 1000);
```

### index.js

```javascript
export default async function run(input) {
  const question = input?.question?.trim() || "";

  // 1. Acknowledge
  const acknowledgment = question
    ? "I see what you're pointing at."
    : "There is no clear input yet.";

  // 2. Assess clarity
  const unclear =
    !question ||
    question.length < 12 ||
    question.includes("confused") ||
    question.includes("stuck") ||
    question.includes("should I");

  // 3. Choose response mode
  let response;
  let next_step;

  if (!question) {
    response =
      "Nothing can be addressed until a concrete situation is described.";
    next_step = "Describe the situation, not the emotion.";
  } else if (unclear) {
    response =
      "This is a signal of uncertainty, not a decision point yet.";
    next_step =
      "State what is happening, what you want, and what feels blocked.";
  } else {
    response =
      "Here is a grounded response, without assuming urgency or certainty: " +
      question;
    next_step =
      "Check whether this response reduces confusion. If not, refine the question.";
  }

  // 4. Return aligned output
  return {
    acknowledgment,
    response,
    next_step
  };
}
```

