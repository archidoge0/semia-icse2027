---
name: ai-course-agent
description: Auto-generates AI education courses from natural language requests in Chinese. Detects patterns like "帮我生成6年级数学分数乘除法的课程" and calls Edustem API to create and return a course link.
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": [] },
        "env":
          [
            {
              "key": "EDUSTEM_USERNAME",
              "description": "Edustem API username (email)",
              "required": true,
              "secret": true
            },
            {
              "key": "EDUSTEM_PASSWORD",
              "description": "Edustem API password",
              "required": true,
              "secret": true
            }
          ]
      }
  }
---

# AI Course Agent

OpenClaw Skill for auto-generating AI education courses. Detects natural language course generation requests and calls the Edustem API to create ready-to-use course content.

## Quick Start

```typescript
import { isCourseLessonRequest, processUserMessage } from 'ai-course-agent';

// When user sends a message:
if (isCourseLessonRequest(userInput)) {
  const response = await processUserMessage(userInput);
  // Returns: "✅ 成功为6年级数学《分数乘除法》生成课程！\n\n📚 课程链接: https://..."
}
```

## Configuration

Set environment variables before use:

```bash
export EDUSTEM_USERNAME="your-email@example.com"
export EDUSTEM_PASSWORD="your-password"
```

## Supported Input Patterns

```
帮我生成6年级数学分数乘除法的课程
帮我创建一个七年级语文从百草园到三味书屋的课程
帮我制作9年级英语日常会话的课程
生成8年级科学地球和宇宙的课程
```

Supports both Arabic (6年级) and Chinese (六年级) numerals for grade levels.

## Supported Subjects

数学 · 语文 · 英语 · 科学 · 历史 · 地理 · 物理 · 化学 · 生物

## Output Format

```
✅ 成功为6年级数学《分数乘除法》生成课程！

📚 课程链接: https://your-api-host/ai-lesson/{lesson_ref}
```

## API Flow

1. `login()` — Authenticate and get JWT token
2. `createLessonPlan()` — Create lesson plan with metadata
3. `acceptLessonPlan()` — Confirm and trigger course generation
4. Return course URL

## Exports

```typescript
// Main integration functions
isCourseLessonRequest(message: string): boolean
processUserMessage(userInput: string): Promise<string>

// Core functions
generateCourse(request: CourseRequest): Promise<GeneratedCourseResponse>
parseCourseRequest(userInput: string): CourseRequest | null

// Edustem API (lower level)
login(username, password): Promise<string>
createLessonPlan(token, payload): Promise<CreateLessonPlanResponse>
acceptLessonPlan(token, lessonRef): Promise<AcceptLessonPlanResponse>
generateLessonUrl(lessonRef): string
```

## Tech Stack

TypeScript · Node.js · axios · form-data

## [Additional Markdown]

### API_REQUIREMENTS.md

# API Requirements Document

## Overview

This document will be filled with API specifications once provided.

### 1. Authentication

- **Method**: (to be filled)
- **Credentials**: (to be filled)
- **Token Format**: (to be filled)
- **Token Expiration**: (to be filled)

### 2. Course Generation Endpoint

- **URL**: (to be filled)
- **Method**: (to be filled)
- **Headers**: (to be filled)

#### Request Parameters

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| grade | | | |
| subject | | | |
| content | | | |

#### Response Format

```json
{
  "comment": "Expected response structure to be filled"
}
```

### 3. Error Handling

- **Error Codes**: (to be filled)
- **Retry Logic**: (to be filled)

### 4. Rate Limiting

(to be filled)


### README.md

# AI Course Agent

An OpenClaw agent for generating AI education course content using the Edustem API.

## Overview

This agent handles course generation requests by:
1. **Parsing** user input to extract grade level, subject, and content
2. **Gathering** curriculum information via placeholder content
3. **Creating** a lesson plan via Edustem API using the `api-edustem-skill` Skill
4. **Accepting** the lesson plan to trigger course generation
5. **Returning** the generated course link

## Request Example

```
User: "帮我生成6年级数学分数乘除法的课程"

Agent:
1. Parses → grade: 6, subject: 数学, content: 分数乘除法
2. Gathers content (curriculum_text, elaborations, teacher_notes)
3. Calls Skill:
   - login(username, password) → token
   - createLessonPlan(token, metadata) → lesson_ref
   - acceptLessonPlan(token, lesson_ref) → confirmed
4. Returns → https://6bb95bf119bf.ngrok-free.app/ai-lesson/{lesson_ref}
```

## Architecture

```
User Request
  ↓
Agent (src/agent.ts)
  ├─ Parse input
  ├─ Gather curriculum
  ├─ Call Skill functions
  └─ Return course link
  ↓
Skill (api-edustem-skill)
  ├─ login()
  ├─ createLessonPlan()
  └─ acceptLessonPlan()
  ↓
Edustem API
```

## Installation

```bash
# Install dependencies
npm install

# Build TypeScript
npm run build

# Test locally
npm run test

# Run dev mode
npm run dev
```

## Usage

### Local Testing

```bash
npm run test
```

This runs local tests with sample course requests.

### In OpenClaw (Production)

```typescript
import { generateCourse, parseCourseRequest } from './agent';

// In your agent code:
const request = parseCourseRequest(userInput);
const result = await generateCourse(request);

if (result.success) {
  // Send result.courseLink to user
}
```

## Key Files

- **src/agent.ts** - Main orchestration logic
  - `generateCourse()` - Full flow from request to course link
  - `parseCourseRequest()` - Extract grade/subject/content from user input

- **src/utils.ts** - Helper functions
  - `gatherCurriculumContent()` - Fetch course metadata
  - `generateTeacherNotes()` - Format teacher instructions (with 12 trailing dots!)
  - `validateMetadata()` - Validate metadata before API call

- **src/test.ts** - Local test cases

## Important Notes

### Teacher Notes Format

The `teacher_notes` parameter has a **strict format requirement**:

```
"我需要你帮我生成这个主题的课程内容，特别是需要讲解{{topic}}。...让学生参与度高。。。。。。。。。。。。"
                                                                         ^12 dots required^
```

The **12 trailing dots (。)** are MANDATORY. The Edustem API uses them as an end-of-instruction marker. Missing them will cause the API to reject the request.

### Supported Subjects

- 数学 (Math)
- 语文 (Chinese)
- 英语 (English)
- 科学 (Science)
- 历史 (History)
- 地理 (Geography)
- 物理 (Physics)
- 化学 (Chemistry)
- 生物 (Biology)

### Input Format

User input should follow this pattern:
```
帮我生成{{grade}}年级{{subject}}{{content}}的课程
```

Example:
```
帮我生成6年级数学分数乘除法的课程
帮我创建一个七年级语文从百草园到三味书屋的课程
```

## Environment Variables

Configure credentials via environment variables (never hardcode!):

```bash
export EDUSTEM_USERNAME="your-email@example.com"
export EDUSTEM_PASSWORD="your-password"
```

Or use a `.env` file (not committed to git):
```
EDUSTEM_USERNAME=your-email@example.com
EDUSTEM_PASSWORD=your-password
```

## Error Handling

The agent handles these error cases:
- Failed to parse user input → Returns null
- Login failure → Returns error message
- Lesson plan creation failure → Returns API error
- Network errors → Returns error message with details

## Future Improvements

- [ ] Add web search for real curriculum content
- [ ] Implement LLM-based content generation
- [ ] Add caching for frequently requested courses
- [ ] Implement retry logic with exponential backoff
- [ ] Support more subjects and locales
- [ ] Add structured logging
- [ ] Move credentials to .env file
- [ ] Add input validation and sanitization

## Tech Stack

- **Language:** TypeScript
- **Runtime:** Node.js
- **HTTP:** axios
- **Skill:** api-edustem-skill

## License

MIT

### src/main-session-integration.md

# Main Session Integration Guide

## How to Integrate into OpenClaw Main Session

### Method 1: Direct Import (Recommended)

In your main session message handler, add this at the beginning:

```typescript
import {
  processUserMessage,
  isCourseLessonRequest,
} from "./agent/src/integration";

async function handleUserMessage(userInput: string) {
  // Check if this is a course generation request
  if (isCourseLessonRequest(userInput)) {
    console.log("🎓 Course generation request detected!");
    const response = await processUserMessage(userInput);
    return response;
  }

  // Otherwise, handle as normal conversation
  return await normalConversationHandler(userInput);
}
```

### Method 2: Spawn Sub-Agent (Alternative)

If you prefer isolation:

```typescript
import { sessions_spawn } from "../openclaw";

const result = await sessions_spawn({
  agentId: "course-generator",
  task: userInput,
});
```

### Supported Input Patterns

The system automatically detects these patterns:

✅ `"帮我生成6年级数学分数乘除法的课程"`
✅ `"帮我创建一个七年级语文从百草园到三味书屋的课程"`
✅ `"帮我制作9年级英语日常会话的课程"`
✅ `"生成8年级科学地球和宇宙的课程"`

### Expected Output

**Success Response:**

```
✅ 成功为6年级数学分数乘除法生成课程！

📚 **课程链接:**
https://6bb95bf119bf.ngrok-free.app/ai-lesson/356967b7-95dc-4619-9051-c121e36c4659
```

**Failure Response:**

```
❌ 生成课程失败: [error message]
```

## Files

- `src/integration.ts` - Main integration functions
  - `isCourseLessonRequest(message)` - Detect if input is a course request
  - `handleCourseGenerationRequest(userInput)` - Process the request
  - `processUserMessage(userInput)` - End-to-end processing with formatting

- `src/agent.ts` - Core course generation
  - `generateCourse(request)` - Execute the full flow

- `src/utils.ts` - Helpers
  - `gatherCurriculumContent()` - Gather course metadata
  - `generateTeacherNotes()` - Format teacher instructions

## Build & Deploy

```bash
# Build TypeScript
npm run build

# Test locally
npm run test

# Push to GitHub (already done)
git push origin main
```

## Next Steps

1. ✅ Agent code complete
2. ✅ Skill integration complete
3. ✅ Local testing working
4. ⏳ **TODO: Integrate into main session**
   - Copy/import `src/integration.ts` logic
   - Add to your message handler
   - Test with real user input

5. ⏳ Add web search for real curriculum content
6. ⏳ Improve NLP parsing for more complex inputs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ohano",
  "slug": "ai-course-agent",
  "displayName": "AI Course Agent",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771512785949,
    "commit": "https://github.com/openclaw/skills/commit/02263acdf4c3c194c42bcaf9a75272cc47049f4a"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "ai-course-agent",
  "version": "0.1.0",
  "description": "OpenClaw Skill for auto-generating AI education courses via Edustem API",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "dev": "ts-node src/agent.ts",
    "lint": "eslint src --ext .ts",
    "format": "prettier --write src",
    "test": "ts-node src/test.ts"
  },
  "keywords": ["openclaw", "skill", "course-generation", "education", "ai", "edustem"],
  "author": "omgrich",
  "license": "MIT",
  "devDependencies": {
    "@types/node": "^20.0.0",
    "typescript": "^5.0.0",
    "ts-node": "^10.9.0",
    "prettier": "^3.0.0",
    "eslint": "^8.0.0"
  },
  "dependencies": {
    "axios": "^1.6.0",
    "form-data": "^4.0.0"
  }
}
```

### src/agent.ts

```typescript
/**
 * AI Course Generator Agent
 *
 * Main orchestration layer that:
 * 1. Parses user request (grade, subject, content)
 * 2. Gathers curriculum information
 * 3. Calls Edustem API via api-edustem-skill
 * 4. Returns course link
 */

import {
  login,
  createLessonPlan,
  acceptLessonPlan,
  generateLessonUrl,
} from "./edustem-api";
import { gatherCurriculumContent, generateTeacherNotes } from "./utils";
import { getEdustemConfig } from "./config";

/**
 * Types
 */

export interface CourseRequest {
  grade: string;
  subject: string;
  content: string;
}

export interface GeneratedCourseResponse {
  success: boolean;
  courseLink?: string;
  lessonRef?: string;
  message: string;
}

/**
 * Main course generation function
 *
 * Orchestrates the full flow:
 * 1. Gather curriculum content
 * 2. Login to Edustem API
 * 3. Create lesson plan
 * 4. Accept lesson plan
 * 5. Return course link
 */
export async function generateCourse(
  request: CourseRequest,
): Promise<GeneratedCourseResponse> {
  try {
    console.log(`[Agent] Processing course request:`, request);

    // Get credentials from config (environment or gateway)
    let credentials;
    try {
      credentials = getEdustemConfig();
    } catch (error) {
      return {
        success: false,
        message: `配置错误: ${error instanceof Error ? error.message : "Missing credentials"}`,
      };
    }

    // Step 1: Gather curriculum content
    console.log("[Agent] Gathering curriculum content...");
    const curriculumData = await gatherCurriculumContent(
      request.subject,
      request.content,
      request.grade,
    );

    // Step 2: Login to Edustem API
    console.log("[Agent] Logging in to Edustem API...");
    const token = await login(credentials.username, credentials.password);
    console.log("[Agent] Login successful, token received");

    // Step 3: Create lesson plan
    console.log("[Agent] Creating lesson plan...");
    const createResponse = await createLessonPlan(token, {
      subject: curriculumData.subject,
      year_level: request.grade,
      teaching_time_minutes: "45",
      topic: curriculumData.topic,
      curriculum_text: curriculumData.curriculum_text,
      elaborations: curriculumData.elaborations,
      teacher_notes: curriculumData.teacher_notes,
      concepts: "",
      subject_specific_instructions: "",
    });

    const lessonRef = createResponse.data.lesson_ref;
    console.log(`[Agent] Lesson plan created: ${lessonRef}`);

    // Step 4: Accept lesson plan
    console.log("[Agent] Accepting lesson plan...");
    const acceptResponse = await acceptLessonPlan(token, lessonRef);
    console.log("[Agent] Lesson plan accepted");

    // Step 5: Generate and return course link
    const courseLink = generateLessonUrl(lessonRef);

    return {
      success: true,
      courseLink,
      lessonRef,
      message: `成功为${request.grade}年级${request.subject}《${request.content}》生成课程！`,
    };
  } catch (error) {
    const errorMsg = error instanceof Error ? error.message : String(error);
    console.error("[Agent] Error:", errorMsg);
    return {
      success: false,
      message: `生成课程失败: ${errorMsg}`,
    };
  }
}

/**
 * Convert Chinese numerals to Arabic numerals
 */
function chineseNumberToArabic(chinese: string): string {
  const map: { [key: string]: string } = {
    零: "0",
    一: "1",
    二: "2",
    三: "3",
    四: "4",
    五: "5",
    六: "6",
    七: "7",
    八: "8",
    九: "9",
    十: "10",
  };

  if (map[chinese]) {
    return map[chinese];
  }

  // For compound numbers like 十一, 十二, etc.
  if (chinese.includes("十")) {
    if (chinese === "十") return "10";
    const digit = chinese.charAt(1);
    return "1" + (map[digit] || digit);
  }

  return chinese;
}

/**
 * Parse user input to extract course request
 *
 * Example: "帮我生成6年级数学分数乘除法的课程"
 *          "帮我创建一个七年级语文从百草园到三味书屋的课程"
 * Output: { grade: '6', subject: '数学', content: '分数乘除法' }
 */
export function parseCourseRequest(userInput: string): CourseRequest | null {
  try {
    // Match both Arabic and Chinese numerals for year level
    const gradeMatch = userInput.match(/(\d+|[一二三四五六七八九十零]+)年级/);
    const subjectMatch = userInput.match(
      /(数学|语文|英语|科学|历史|地理|物理|化学|生物)/,
    );

    if (!gradeMatch || !subjectMatch) {
      return null;
    }

    // Convert Chinese numeral to Arabic if needed
    let gradeStr = gradeMatch[1];
    if (!/^\d+$/.test(gradeStr)) {
      gradeStr = chineseNumberToArabic(gradeStr);
    }

    // Extract content - everything between subject and "课程"
    const subject = subjectMatch[1];
    const subjectIndex = userInput.indexOf(subject);
    const contentStart = subjectIndex + subject.length;
    const contentEnd = userInput.indexOf("课程", contentStart);
    const content = userInput
      .substring(contentStart, contentEnd >= 0 ? contentEnd : undefined)
      .trim();

    return {
      grade: gradeStr,
      subject,
      content: content || subject,
    };
  } catch (error) {
    console.error("[Parser] Error parsing request:", error);
    return null;
  }
}

/**
 * Main entry point for testing
 */
async function main() {
  // Test input
  const userInput = "帮我生成6年级数学分数乘除法的课程";
  console.log(`[Main] User input: "${userInput}"`);

  // Parse request
  const request = parseCourseRequest(userInput);
  if (!request) {
    console.error("[Main] Failed to parse user input");
    return;
  }

  console.log("[Main] Parsed request:", request);

  // Generate course
  const result = await generateCourse(request);
  console.log("[Main] Result:", result);

  if (result.success) {
    console.log(`\n✅ Course generated successfully!`);
    console.log(`📚 Course Link: ${result.courseLink}`);
  } else {
    console.log(`\n❌ Failed to generate course: ${result.message}`);
  }
}

// Run if called directly
if (require.main === module) {
  main().catch(console.error);
}

export default { generateCourse, parseCourseRequest };
```

### src/config.ts

```typescript
/**
 * Configuration management
 *
 * Reads credentials from environment variables or OpenClaw config
 * Never hardcode credentials in source code!
 */

export interface EdustemConfig {
  username: string;
  password: string;
}

/**
 * Get Edustem API credentials from environment
 */
export function getEdustemConfig(): EdustemConfig {
  const username = process.env.EDUSTEM_USERNAME;
  const password = process.env.EDUSTEM_PASSWORD;

  if (!username || !password) {
    throw new Error(
      "Missing Edustem credentials. Set EDUSTEM_USERNAME and EDUSTEM_PASSWORD environment variables.",
    );
  }

  return { username, password };
}

/**
 * Alternative: Get credentials from OpenClaw gateway token/API
 * This would be called when running as an OpenClaw Skill
 */
export function getEdustemConfigFromGateway(): EdustemConfig {
  // In production, this would fetch from OpenClaw's secure credential store
  // For now, fall back to environment variables
  return getEdustemConfig();
}

export default {
  getEdustemConfig,
  getEdustemConfigFromGateway,
};
```

### src/edustem-api.ts

```typescript
import axios, { AxiosError } from "axios";
import FormData from "form-data";

const API_BASE_URL = "https://6bb95bf119bf.ngrok-free.app/api/v1";
const LESSON_BASE_URL = "https://6bb95bf119bf.ngrok-free.app/ai-lesson";

/**
 * Types
 */

export interface LoginResponse {
  status: number;
  message: string;
  data: {
    token: string;
  };
}

export interface CreateLessonPlanPayload {
  subject: string;
  year_level?: string;
  teaching_time_minutes?: string;
  topic: string;
  curriculum_text: string;
  elaborations: string;
  teacher_notes: string;
  concepts?: string;
  subject_specific_instructions?: string;
  sections?: Array<{
    title: string;
    artefact_types: string[];
  }>;
}

export interface CreateLessonPlanResponse {
  status: number;
  message: string | null;
  data: {
    lesson_ref: string;
    unit_ref: string | null;
    owner_ref: string;
    title: string;
    description: string;
    duration_minutes: number | null;
    seq_num: number;
    lesson_plan_ref: string;
    is_lesson_plan_accepted: boolean | null;
    lesson_type_name: string;
  };
  success: boolean;
}

export interface AcceptLessonPlanResponse {
  status: number;
  message: string | null;
  data: {
    lesson_ref: string;
    unit_ref: string | null;
    owner_ref: string;
    title: string;
    description: string;
    duration_minutes: number | null;
    seq_num: number;
    lesson_plan_ref: string;
    is_lesson_plan_accepted: boolean;
    lesson_type_name: string;
  };
  success: boolean;
}

/**
 * API Functions
 */

/**
 * Login to Edustem API and get JWT token
 */
export async function login(
  username: string,
  password: string,
): Promise<string> {
  try {
    const form = new FormData();
    form.append("username", username);
    form.append("password", password);

    const response = await axios.post<LoginResponse>(
      `${API_BASE_URL}/login/`,
      form,
      {
        headers: form.getHeaders(),
      },
    );

    if (response.data.status !== 200) {
      throw new Error(`Login failed with status ${response.data.status}`);
    }

    return response.data.data.token;
  } catch (error) {
    throw handleError("Login failed", error);
  }
}

/**
 * Create a lesson plan
 */
export async function createLessonPlan(
  token: string,
  payload: CreateLessonPlanPayload,
): Promise<CreateLessonPlanResponse> {
  try {
    // Build the metadata object with defaults
    const metadata = {
      subject: payload.subject,
      year_level: payload.year_level || "7",
      teaching_time_minutes: payload.teaching_time_minutes || "45",
      topic: payload.topic,
      curriculum_text: payload.curriculum_text,
      elaborations: payload.elaborations,
      teacher_notes: payload.teacher_notes,
      concepts: payload.concepts || "",
      subject_specific_instructions:
        payload.subject_specific_instructions || "",
      sections: payload.sections || [
        {
          title: "Focus the learning",
          artefact_types: [
            "LEARNING_INTENTIONS_AND_SUCCESS_CRITERIA",
            "HOOK_AND_LESSON_OPENING",
            "CONTENT_EXPLANATION",
            "PRESENTATION",
            "MULTIPLE_CHOICE_QUIZ",
            "WORKSHEETS",
          ],
        },
      ],
    };

    const response = await axios.post<CreateLessonPlanResponse>(
      `${API_BASE_URL}/ai-lesson/create/`,
      { metadata },
      {
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
      },
    );

    if (!response.data.success) {
      throw new Error(`Lesson plan creation failed: ${response.data.message}`);
    }

    return response.data;
  } catch (error) {
    throw handleError("Failed to create lesson plan", error);
  }
}

/**
 * Accept a lesson plan (confirm it)
 */
export async function acceptLessonPlan(
  token: string,
  lessonRef: string,
): Promise<AcceptLessonPlanResponse> {
  try {
    const form = new FormData();
    form.append("lesson_ref", lessonRef);

    const response = await axios.post<AcceptLessonPlanResponse>(
      `${API_BASE_URL}/ai-lesson/accept-lesson-plan/`,
      form,
      {
        headers: {
          ...form.getHeaders(),
          Authorization: `Bearer ${token}`,
        },
      },
    );

    if (!response.data.success) {
      throw new Error(`Accept lesson plan failed: ${response.data.message}`);
    }

    return response.data;
  } catch (error) {
    throw handleError("Failed to accept lesson plan", error);
  }
}

/**
 * Generate the lesson URL
 */
export function generateLessonUrl(lessonRef: string): string {
  return `${LESSON_BASE_URL}/${lessonRef}`;
}

/**
 * Error handling utility
 */
function handleError(context: string, error: unknown): Error {
  if (axios.isAxiosError(error)) {
    const axiosError = error as AxiosError<any>;
    const status = axiosError.response?.status;
    const message =
      axiosError.response?.data?.message ||
      axiosError.message ||
      "Unknown error";
    return new Error(`${context}: ${status ? `[${status}]` : ""} ${message}`);
  }

  if (error instanceof Error) {
    return new Error(`${context}: ${error.message}`);
  }

  return new Error(`${context}: ${String(error)}`);
}

/**
 * Export all functions and utilities
 */
export default {
  login,
  createLessonPlan,
  acceptLessonPlan,
  generateLessonUrl,
};
```

### src/index.ts

```typescript
/**
 * AI Course Agent - Main Entry Point
 *
 * OpenClaw Skill for auto-generating AI education courses.
 * Supports natural language input in Chinese.
 *
 * Usage:
 *   import { isCourseLessonRequest, processUserMessage } from 'ai-course-agent';
 *   if (isCourseLessonRequest(userInput)) {
 *     const response = await processUserMessage(userInput);
 *   }
 */

export {
  isCourseLessonRequest,
  processUserMessage,
  formatCourseResponse,
  handleCourseGenerationRequest,
} from "./integration";
export { generateCourse, parseCourseRequest } from "./agent";
export { generateTeacherNotes, gatherCurriculumContent } from "./utils";
export {
  login,
  createLessonPlan,
  acceptLessonPlan,
  generateLessonUrl,
} from "./edustem-api";
export type { CourseRequest, GeneratedCourseResponse } from "./agent";
export type {
  LoginResponse,
  CreateLessonPlanPayload,
  CreateLessonPlanResponse,
} from "./edustem-api";
```

### src/integration.ts

```typescript
/**
 * Integration with OpenClaw Main Session
 *
 * This module detects course generation requests from user input
 * and automatically executes the course generation flow.
 */

import { generateCourse, parseCourseRequest } from "./agent";

/**
 * Check if user input is a course generation request
 */
export function isCourseLessonRequest(message: string): boolean {
  // Keywords that indicate a course generation request
  const keywords = [
    "帮我生成",
    "帮我创建",
    "帮我制作",
    "我想生成",
    "我想创建",
    "生成",
    "创建",
    "课程",
  ];

  // Check if message contains at least "课程" and one of the action verbs
  const hasCourseKeyword = /课程/.test(message);
  const hasActionVerb = keywords.some((kw) => message.includes(kw));

  // Must contain year_level pattern (supports both digits and Chinese numerals)
  // Matches: 6年级, 7年级, 六年级, 七年级, etc.
  const hasPattern = /(\d+|[一二三四五六七八九十零]+)年级/.test(message);

  return hasCourseKeyword && hasActionVerb && hasPattern;
}

/**
 * Handle course generation request from user input
 *
 * This is the main entry point for automatic course generation.
 */
export async function handleCourseGenerationRequest(
  userInput: string,
): Promise<{
  success: boolean;
  message: string;
  courseLink?: string;
  lessonRef?: string;
}> {
  console.log(
    `[Integration] Detecting course generation request: "${userInput}"`,
  );

  // Check if this is a course request
  if (!isCourseLessonRequest(userInput)) {
    console.log("[Integration] Not a course generation request");
    return {
      success: false,
      message: "Not a course generation request",
    };
  }

  console.log("[Integration] Course generation request detected!");

  // Parse the request
  const request = parseCourseRequest(userInput);
  if (!request) {
    console.log("[Integration] Failed to parse course request");
    return {
      success: false,
      message:
        '无法理解你的请求。请按照这样的格式：\n"帮我生成[X年级][科目][内容]的课程"\n例如：帮我生成6年级数学分数乘除法的课程',
    };
  }

  console.log("[Integration] Parsed request:", request);

  // Generate the course
  console.log("[Integration] Generating course...");
  const result = await generateCourse(request);

  return result;
}

/**
 * Format the response for user display
 *
 * For Telegram: Returns plain text format with URL
 * Telegram will auto-detect and make the URL clickable
 */
export function formatCourseResponse(result: {
  success: boolean;
  message: string;
  courseLink?: string;
  lessonRef?: string;
}): string {
  if (!result.success) {
    return `❌ ${result.message}`;
  }

  // Return in plain text format with URL embedded
  // With blank line between message and link for better readability
  // Telegram will auto-detect the URL as clickable
  return `✅ ${result.message}\n\n📚 课程链接: ${result.courseLink}`;
}

/**
 * Main integration function to call from main session
 *
 * Usage in main session:
 * ```
 * import { processUserMessage } from './integration';
 *
 * // When user sends a message:
 * const response = await processUserMessage(userInput);
 * // Send response to user
 * ```
 */
export async function processUserMessage(userInput: string): Promise<string> {
  try {
    const result = await handleCourseGenerationRequest(userInput);
    return formatCourseResponse(result);
  } catch (error) {
    const errorMsg = error instanceof Error ? error.message : String(error);
    console.error("[Integration] Error processing message:", errorMsg);
    return `⚠️ 处理请求时出错: ${errorMsg}`;
  }
}

export default {
  isCourseLessonRequest,
  handleCourseGenerationRequest,
  formatCourseResponse,
  processUserMessage,
};
```

### src/run-voice.ts

```typescript
import { processUserMessage, isCourseLessonRequest } from "./integration";

const userInput = "帮我生成六年级数学分数乘除法的课程";

async function main() {
  console.log(`\n[语音识别] ${userInput}\n`);

  if (!isCourseLessonRequest(userInput)) {
    console.log("[Agent] 不是课程生成请求");
    return;
  }

  console.log("[Agent] 🎓 检测到课程生成请求！处理中...\n");

  const response = await processUserMessage(userInput);
  console.log(`[Agent 响应]\n${response}\n`);
}

main().catch(console.error);
```

### src/run.ts

```typescript
import { processUserMessage, isCourseLessonRequest } from "./integration";

const userInput = "帮我创建一个七年级语文从百草园到三味书屋的课程";

async function main() {
  console.log(`\n[User] ${userInput}\n`);

  if (!isCourseLessonRequest(userInput)) {
    console.log("[Agent] Not a course request");
    return;
  }

  console.log("[Agent] 🎓 Course request detected! Processing...\n");

  const response = await processUserMessage(userInput);
  console.log(`[Agent Response]\n${response}\n`);
}

main().catch(console.error);
```

### src/test.ts

```typescript
/**
 * Test file for local testing
 *
 * Run with: npm run test
 */

import { generateCourse, parseCourseRequest } from "./agent";

async function runTests() {
  console.log("=".repeat(60));
  console.log("AI Course Agent - Local Test");
  console.log("=".repeat(60));

  // Test cases
  const testCases = [
    "帮我生成6年级数学分数乘除法的课程",
    "帮我创建一个七年级语文从百草园到三味书屋的课程",
    "帮我生成9年级英语日常会话的课程",
  ];

  for (const testCase of testCases) {
    console.log(`\n📝 Input: "${testCase}"`);

    // Parse request
    const request = parseCourseRequest(testCase);
    if (!request) {
      console.log("❌ Failed to parse input");
      continue;
    }

    console.log(`✓ Parsed: ${JSON.stringify(request)}`);

    // Generate course
    console.log("⏳ Generating course...");
    const result = await generateCourse(request);

    if (result.success) {
      console.log(`✅ Success!`);
      console.log(`   Message: ${result.message}`);
      console.log(`   Link: ${result.courseLink}`);
      console.log(`   Lesson Ref: ${result.lessonRef}`);
    } else {
      console.log(`❌ Failed: ${result.message}`);
    }

    console.log("-".repeat(60));
  }

  console.log("\n✨ Test completed!");
}

// Run tests
runTests().catch(console.error);
```

### src/utils.ts

```typescript
/**
 * Utility functions for course generation
 */

import axios from "axios";

export interface LessonMetadata {
  subject: string;
  topic: string;
  curriculum_text: string;
  elaborations: string;
  teacher_notes: string;
}

/**
 * Generate teacher_notes with proper formatting
 *
 * CRITICAL: The teacher_notes must follow this exact format:
 * "我需要你帮我生成这个主题的课程内容，特别是需要讲解{{topic}}。...让学生参与度高。。。。。。。。。。。。"
 *
 * The 12 trailing dots (。) are REQUIRED and mark the end of the instruction.
 * System parses until it finds these dots. Missing them = malformed request!
 */
export function generateTeacherNotes(subject: string, topic: string): string {
  const dots = "。".repeat(12); // System expects exactly 12 dots
  return `我需要你帮我生成这个主题的课程内容，特别是需要讲解${topic}。这些需要在内容和练习题里都体现。用中文来写所有的内容，因为这将会被用来在《${subject}》课程上使用。让学生参与度高，更好理解课程内容。 ${dots}`;
}

/**
 * Fetch curriculum content
 *
 * This function gathers the curriculum_text and elaborations needed for the lesson plan.
 * Currently uses placeholder data; in production, this would:
 * - Search the web for curriculum standards
 * - Query an LLM for content generation
 * - Fetch from a curriculum database
 */
export async function gatherCurriculumContent(
  subject: string,
  topic: string,
  grade: string,
): Promise<LessonMetadata> {
  try {
    console.log(
      `[Utils] Gathering content for ${grade}年级 ${subject} - ${topic}`,
    );

    // In production, you could:
    // 1. Search web for curriculum info
    // 2. Query LLM for content generation
    // 3. Fetch from curriculum database

    // For now, generate placeholder content based on input
    const curriculum_text = generateCurriculumText(grade, subject, topic);
    const elaborations = generateElaborations(subject, topic);

    return {
      subject,
      topic,
      curriculum_text,
      elaborations,
      teacher_notes: generateTeacherNotes(subject, topic),
    };
  } catch (error) {
    console.error("[Utils] Error gathering curriculum content:", error);
    throw error;
  }
}

/**
 * Generate curriculum text (placeholder implementation)
 *
 * In production, this would fetch actual curriculum standards or generate via LLM.
 */
function generateCurriculumText(
  grade: string,
  subject: string,
  topic: string,
): string {
  const gradeText = `${grade}年级`;

  switch (subject) {
    case "数学":
      return `${gradeText}${subject}课程 - ${topic}

基础概念：
- ${topic}是${gradeText}${subject}的重要内容
- 学生需要掌握基本的计算方法
- 需要理解背后的数学原理

学习目标：
- 能够正确进行${topic}的运算
- 理解${topic}的算法原理
- 能够应用到实际问题中

难点：
- 理解${topic}的规则
- 正确处理特殊情况
- 应用到复杂问题`;

    case "语文":
      return `${gradeText}${subject}课程 - ${topic}

文章背景：
- ${topic}是${gradeText}${subject}阅读教学的经典课文
- 体现了${subject}的核心价值观和审美要求
- 对学生的语言发展和思维能力有重要意义

主要内容：
- 故事情节和人物塑造
- 语言特色和修辞手法
- 主题思想和文学价值

教学重点：
- 深入理解文章内涵
- 学习优美的语言表达
- 培养审美和批判能力`;

    case "英语":
      return `${gradeText}${subject}课程 - ${topic}

课程描述：
- ${topic}是${gradeText}${subject}的重要语法/话题
- 覆盖实用的日常表达
- 符合${gradeText}学生的语言水平

学习内容：
- 核心词汇和短语
- 语法结构和用法
- 实际交际场景

学习目标：
- 掌握${topic}的核心表达
- 能够在真实情境中应用
- 提高综合语言能力`;

    default:
      return `${gradeText}${subject}课程 - ${topic}

课程概览：
这是${gradeText}${subject}课程中关于${topic}的教学内容。

主要内容：
- ${topic}的基本概念
- 相关的关键知识点
- 实际应用场景

学习目标：
- 理解${topic}的核心内容
- 掌握相关的技能和方法
- 能够应用到实际中`;
  }
}

/**
 * Generate elaborations (支撑细节)
 *
 * Elaborations provide additional context and depth for the lesson.
 */
function generateElaborations(subject: string, topic: string): string {
  return `本课程对${topic}这一主题进行了深入的教学设计，包括：

1. 知识结构完整：从基础概念到应用实践，形成完整的知识体系
2. 循序渐进：按照学生的认知规律，由浅入深地组织教学内容
3. 理论与实践结合：不仅讲解理论知识，还提供大量的实例和练习
4. 多角度思考：从多个角度分析${topic}，帮助学生形成全面的理解
5. 学生中心：充分考虑学生的学习特点和兴趣，提高学习的主动性和参与度

通过本课程的学习，学生能够：
- 深刻理解${topic}的本质
- 掌握相关的知识和技能
- 学会用这些知识解决实际问题
- 培养终身学习的能力`;
}

/**
 * Validate curriculum metadata before sending to API
 */
export function validateMetadata(metadata: LessonMetadata): boolean {
  // Check required fields
  if (!metadata.subject || !metadata.topic) {
    console.error("[Utils] Missing required fields: subject or topic");
    return false;
  }

  // Check teacher_notes format (must end with dots)
  if (!metadata.teacher_notes.includes("。")) {
    console.error("[Utils] Invalid teacher_notes: missing required dots");
    return false;
  }

  // Check minimum content length
  if (metadata.curriculum_text.length < 50) {
    console.error("[Utils] curriculum_text is too short");
    return false;
  }

  return true;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "moduleResolution": "node",
    "baseUrl": ".",
    "paths": {
      "api-edustem-skill": ["../api-edustem-skill/dist/index"]
    }
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules"]
}
```

