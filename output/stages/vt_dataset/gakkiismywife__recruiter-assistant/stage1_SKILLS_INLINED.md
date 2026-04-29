---
name: recruiter-assistant
description: "A comprehensive recruitment workflow assistant designed to automate resume screening, interview question generation, and interview note summarization. Optimized for engineering roles like Golang and PHP. Use when you need to: (1) Evaluate a candidate's resume against job requirements (dynamic language/experience), (2) Generate targeted technical interview questions, or (3) Summarize and format interview feedback."
---

# Recruiter Assistant 🦞

This skill implements the recruitment efficiency workflow designed for technical hiring teams.

## Workflows

### 1. Resume Screening
Evaluate a resume (text, PDF, or image) against dynamic job requirements.
- Use `node scripts/screen_resume.js` to process local files with custom criteria.
- Command syntax: `node scripts/screen_resume.js <path_to_resume> --lang <language> --yoe <years_of_experience>`
- Example: `node scripts/screen_resume.js resume.pdf --lang Golang --yoe 5-10`
- Result: Returns a structured evaluation (score, pros/cons, fit recommendation) based on the provided parameters.

### 2. Interview Question Generation
Generate deep-dive technical questions based on the candidate's specific project experience and the job role.
- Command syntax: `node scripts/generate_questions.js <path_to_screening_result_json>`
- Focus: Targets weak points identified during screening and role-specific core competencies.

### 3. Interview Note Summarization
Transform messy interview notes into a professional evaluation report.
- Command syntax: `node scripts/summarize_interview.js <path_to_notes_file>`
- Format: Uses the template in `assets/report-template.md`.

## Job Specific Criteria
Base hiring criteria for common roles are stored in [references/hiring-criteria.md](references/hiring-criteria.md). These act as default templates that are combined with user-provided dynamic arguments.

## Core Principles
- **Accuracy First**: Do not hallucinate skills; only extract what is explicitly mentioned.
- **Consistency**: Use the standard scoring rubric defined in references.
- **Dynamic Flexibility**: Always prioritize the `--lang` and `--yoe` arguments provided by the user over defaults.

## [Additional Markdown]

### assets/report-template.md

# Interview Evaluation Report

## Candidate Information
- **Name**: {{name}}
- **Position**: {{position}}
- **Interview Date**: {{date}}
- **Overall Score**: {{score}}/10

---

## 1. Technical Depth
{{technical_notes}}

## 2. Communication Skills
{{communication_notes}}

## 3. Culture Fit & Growth
{{soft_skills_notes}}

## 4. Pros & Cons
- **Pros**: 
  - {{pro1}}
- **Cons**:
  - {{con1}}

---

## Conclusion & Recommendation
**Result**: {{status}} (Hire / Strong Hire / No Hire)
**Reasoning**: {{final_reasoning}}

### references/hiring-criteria.md

# Hiring Criteria (2026)

## 1. Golang Engineer (All Levels)

### Common Requirements:
- **Core Tech**: Go, MongoDB, Redis, Kafka, gRPC, Microservices.
- **Experience**: 2-5 years relevant experience.
- **Competencies**: Business development, code quality, troubleshooting, fast learner.

### Level Specifics:
- **Junior**: Focus on syntax, standard library, and basic concurrency.
- **Middle**: Focus on system design, optimization, and project lifecycle.
- **Senior**: Focus on architecture, performance tuning, and leading technical initiatives.

## 2. PHP Engineer

### Requirements:
- **Core Tech**: PHP, MySQL, Redis, Frameworks (Laravel/Symfony).
- **Competencies**: Large-scale system maintenance, performance optimization.

## Scoring Rubric (0-100)
- **90-100**: Perfect fit; exceeds requirements in multiple areas.
- **75-89**: Strong candidate; matches all core requirements.
- **60-74**: Potential fit; some gaps in non-core areas.
- **<60**: Not a fit; major core skill missing.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gakkiismywife",
  "slug": "recruiter-assistant",
  "displayName": "Recruiter Assistant",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771920979396,
    "commit": "https://github.com/openclaw/skills/commit/51625320aaccb440cdb22ad1f13dcdd38b2473c4"
  },
  "history": []
}
```

### scripts/generate_questions.js

```javascript
#!/usr/bin/env node

/**
 * Question Generation Script
 */

const fs = require('fs');
const path = require('path');

const inputPath = process.argv[2];

if (!inputPath) {
  console.error('Usage: node generate_questions.js <path_to_screening_result_json>');
  process.exit(1);
}

try {
  const content = fs.readFileSync(inputPath, 'utf8');
  console.log('--- SCREENING RESULT START ---');
  console.log(content);
  console.log('--- SCREENING RESULT END ---');
  console.log('\n[AGENT INSTRUCTION]: Based on the screening result above, generate 5-8 deep-dive technical interview questions. Focus on the candidate\'s experience with Go/PHP and specific projects mentioned.');
} catch (e) {
  console.error('Error reading file:', e.message);
  process.exit(1);
}
```

### scripts/screen_resume.js

```javascript
#!/usr/bin/env node

/**
 * Resume Screening Script (Dynamic Version)
 */

const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const resumePath = args[0];

// Parse simple flags
let lang = 'General Backend';
let yoe = 'Any';

for (let i = 0; i < args.length; i++) {
  if (args[i] === '--lang') lang = args[i+1];
  if (args[i] === '--yoe') yoe = args[i+1];
}

if (!resumePath) {
  console.error('Usage: node screen_resume.js <path_to_resume> --lang <language> --yoe <yoe>');
  process.exit(1);
}

try {
  const content = fs.readFileSync(resumePath, 'utf8');
  console.log('--- SYSTEM CONFIGURATION ---');
  console.log(`Target Language: ${lang}`);
  console.log(`Experience Requirement: ${yoe} years`);
  console.log('----------------------------\n');
  console.log('--- RESUME CONTENT START ---');
  console.log(content);
  console.log('--- RESUME CONTENT END ---');
  console.log(`\n[AGENT INSTRUCTION]: Evaluate this resume specifically for a ${lang} position with ${yoe} years of experience. Refer to references/hiring-criteria.md for the baseline scoring rubric. Provide a score (0-100), pros/cons, and a Hire/No-Hire recommendation.`);
} catch (e) {
  console.error('Error reading file:', e.message);
  process.exit(1);
}
```

### scripts/summarize_interview.js

```javascript
#!/usr/bin/env node

/**
 * Interview Summarization Script
 */

const fs = require('fs');
const path = require('path');

const notesPath = process.argv[2];

if (!notesPath) {
  console.error('Usage: node summarize_interview.js <path_to_notes_file>');
  process.exit(1);
}

try {
  const content = fs.readFileSync(notesPath, 'utf8');
  console.log('--- INTERVIEW NOTES START ---');
  console.log(content);
  console.log('--- INTERVIEW NOTES END ---');
  console.log('\n[AGENT INSTRUCTION]: Summarize these interview notes into the format defined in assets/report-template.md. Be objective and concise.');
} catch (e) {
  console.error('Error reading file:', e.message);
  process.exit(1);
}
```

