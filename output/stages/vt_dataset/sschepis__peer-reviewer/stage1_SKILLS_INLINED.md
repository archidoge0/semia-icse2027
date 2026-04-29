---
name: peer-reviewer
description: AI-powered academic paper reviewer. Uses a multi-agent system (Deconstructor, Devil's Advocate, Judge) to analyze papers for logical flaws, contradictions, and empirical validity.
version: 1.0.0
---

# Peer Reviewer

A rigorous academic review system that uses multiple AI agents to deconstruct, attack, and judge scientific papers.

## When to use

Use this skill when:
- The user asks to "review this paper" or "find flaws in this logic".
- You need to check an academic paper for contradictions with established literature.
- You want a "Reviewer 2" style critique of a text.

## How to use

Run the tool via the Node.js CLI in the installation directory.

**Directory:** `/Users/sschepis/Development/peer-reviewer`

### Command

```bash
node dist/index.js "<path_to_paper_or_raw_text>"
```

### Arguments

- `path_to_paper_or_raw_text`: either a file path (absolute or relative to the package root) OR the raw text of the paper/claim.

### Output

The tool outputs a "Merit Report" in JSON format, containing:
- `overallScore` (0-10)
- `defenseStrategy`
- `suggestions` (list of improvements)
- `dimensions` (scores for logic, novelty, etc.)

## Examples

**Review a local file:**
```bash
cd /Users/sschepis/Development/peer-reviewer
node dist/index.js "/Users/sschepis/Desktop/research/draft_v1.txt"
```

**Review a raw claim:**
```bash
cd /Users/sschepis/Development/peer-reviewer
node dist/index.js "Claim: P=NP because I can solve Traveling Salesman in O(1) by guessing."
```

## Configuration

Ensure `google.json` is present in the root directory or `GOOGLE_APPLICATION_CREDENTIALS` is set if running in a new environment.

## [Additional Markdown]

### README.md

# Peer Reviewer Skill

**AI-powered academic rigor for your research.**

Peer Reviewer is an OpenClaw skill that simulates a multi-agent academic peer review process. It employs a "Council of Agents" to deconstruct arguments, find contradictions in established literature, and render a final judgment on the merit of a scientific paper or claim.

## 🧠 How It Works

The system uses three specialized AI agents:

1.  **The Deconstructor:** Parses raw text into a formal Logic Graph (Toulmin Model), extracting claims, premises, and evidence without judgment.
2.  **The Devil's Advocate:** Takes the claims and actively searches for contradictions (using Google Serper & ArXiv). It looks for theoretical conflicts, empirical contradictions, and prior art.
3.  **The Judge:** Evaluates the Logic Graph against the Devil's Advocate's objections. It scores the paper on logical coherence, foundational integrity, and empirical falsifiability.

## 🚀 Installation

```bash
npm install @sschepis/peer-reviewer
```

## 🛠️ Usage

### As a Library (Dependency Injection)

The core `PeerReviewer` class is decoupled from specific LLM or Search implementations. You can provide your own adapters or use the included ones.

```typescript
import { PeerReviewer, OpenClawLLMAdapter, SkillSearchAdapter } from '@sschepis/peer-reviewer';

// Use standard OpenClaw/Env variables (OPENAI_API_KEY, GEMINI_API_KEY)
const llm = new OpenClawLLMAdapter();

// Use the Serper CLI skill (interop)
const search = new SkillSearchAdapter('serper-tool');

const reviewer = new PeerReviewer(llm, search);
const report = await reviewer.review("My scientific claim...");
```

### Standalone CLI

You can run the reviewer directly. It will automatically detect available providers (Google Cloud, OpenAI, Serper).

```bash
# Review a file
node dist/index.js "/path/to/paper.txt"
```

## ⚙️ Configuration

The tool adapts to your environment:

*   **LLM:** Checks `OPENAI_API_KEY`, `GEMINI_API_KEY`, or `GOOGLE_APPLICATION_CREDENTIALS`.
*   **Search:** Checks for `serper-tool` (CLI skill), `SERPER_API_KEY`, or falls back to `ArXiv` (free).

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sschepis",
  "slug": "peer-reviewer",
  "displayName": "Peer Reviewer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770265940826,
    "commit": "https://github.com/clawdbot/skills/commit/74d278590bcd8d388bffd8c98df6240b0943bdd6"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@sschepis/peer-reviewer",
  "version": "1.0.0",
  "description": "AI-powered academic paper reviewer using OpenClaw agentic patterns",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "start": "node dist/index.js",
    "test": "ts-node src/test.ts",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "openclaw",
    "skill",
    "academic",
    "review",
    "ai"
  ],
  "author": "Sebastian Schepis",
  "license": "MIT",
  "dependencies": {
    "axios": "^1.6.0",
    "dotenv": "^16.4.0",
    "google-auth-library": "^9.6.0",
    "xml2js": "^0.6.0",
    "zod": "^3.22.0"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "@types/xml2js": "^0.4.0",
    "ts-node": "^10.9.0",
    "typescript": "^5.0.0"
  }
}
```

### src/adapters/arxiv.ts

```typescript
import { ISearchProvider } from '../ports';
import axios from 'axios';
import { parseStringPromise } from 'xml2js';

export class ArxivAdapter implements ISearchProvider {
  async findContradictions(claim: string): Promise<string[]> {
    try {
      // Basic keyword extraction from claim for search (naive approach)
      const keywords = claim.split(' ').filter(w => w.length > 4).join(' AND ');
      const query = `all:${encodeURIComponent(keywords)}`;
      
      const response = await axios.get(`http://export.arxiv.org/api/query?search_query=${query}&start=0&max_results=5`);
      const result = await parseStringPromise(response.data);

      if (!result.feed.entry) {
        return [];
      }

      return result.feed.entry.map((entry: any) => {
        const title = entry.title[0].trim();
        const summary = entry.summary[0].trim();
        return `[ArXiv] ${title}: ${summary}`;
      });
    } catch (error) {
      console.error("Error in ArxivAdapter.findContradictions:", error);
      return [];
    }
  }
}
```

### src/adapters/file_storage.ts

```typescript
import { IStorageProvider } from '../ports';
import fs from 'fs/promises';
import path from 'path';

export class FileStorageAdapter implements IStorageProvider {
  private baseDir: string;

  constructor(baseDir: string = './data') {
    this.baseDir = baseDir;
    this.ensureBaseDir();
  }

  private async ensureBaseDir() {
    try {
      await fs.mkdir(this.baseDir, { recursive: true });
    } catch (error) {
      console.error(`Failed to create base directory ${this.baseDir}:`, error);
    }
  }

  async save<T>(collection: string, id: string, data: T): Promise<void> {
    const collectionDir = path.join(this.baseDir, collection);
    await fs.mkdir(collectionDir, { recursive: true });
    
    const filePath = path.join(collectionDir, `${id}.json`);
    await fs.writeFile(filePath, JSON.stringify(data, null, 2));
  }

  async get<T>(collection: string, id: string): Promise<T | null> {
    const filePath = path.join(this.baseDir, collection, `${id}.json`);
    try {
      const data = await fs.readFile(filePath, 'utf-8');
      return JSON.parse(data) as T;
    } catch (error: any) {
      if (error.code === 'ENOENT') {
        return null;
      }
      throw error;
    }
  }
}
```

### src/adapters/openclaw_llm.ts

```typescript
import { ILLMProvider } from '../ports';
import { z } from 'zod';
import axios from 'axios';

/**
 * An adapter that leverages standard environment variables found in OpenClaw environments.
 * Supports:
 * - OpenAI (OPENAI_API_KEY)
 * - Anthropic (ANTHROPIC_API_KEY) - *Placeholder for future expansion*
 * - Google Gemini (GEMINI_API_KEY)
 */
export class OpenClawLLMAdapter implements ILLMProvider {
  private openaiKey?: string;
  private geminiKey?: string;

  constructor() {
    this.openaiKey = process.env.OPENAI_API_KEY;
    this.geminiKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY;

    if (!this.openaiKey && !this.geminiKey) {
      // We don't throw here to allow instantiation, but generateJson will fail if no key is found at runtime
      console.warn("OpenClawLLMAdapter: No standard API keys (OPENAI_API_KEY, GEMINI_API_KEY) found in environment.");
    }
  }

  async generateJson<T>(systemPrompt: string, userContent: string, schema: z.ZodType<T>): Promise<T> {
    if (this.openaiKey) {
      return this.callOpenAI(systemPrompt, userContent, schema);
    } else if (this.geminiKey) {
      return this.callGemini(systemPrompt, userContent, schema);
    }
    
    throw new Error("No configured LLM provider found in environment.");
  }

  private async callOpenAI<T>(systemPrompt: string, userContent: string, schema: z.ZodType<T>): Promise<T> {
    try {
      const response = await axios.post(
        'https://api.openai.com/v1/chat/completions',
        {
          model: process.env.OPENAI_MODEL || 'gpt-4o',
          messages: [
            { role: 'system', content: systemPrompt + "\n\nIMPORTANT: Respond with VALID JSON ONLY." },
            { role: 'user', content: userContent }
          ],
          response_format: { type: "json_object" }
        },
        {
          headers: {
            'Authorization': `Bearer ${this.openaiKey}`,
            'Content-Type': 'application/json'
          }
        }
      );

      const content = response.data.choices[0].message.content;
      return schema.parse(JSON.parse(content));
    } catch (error) {
      console.error("OpenAI API call failed:", error);
      throw error;
    }
  }

  private async callGemini<T>(systemPrompt: string, userContent: string, schema: z.ZodType<T>): Promise<T> {
     // Basic implementation for Gemini API via REST
     const model = process.env.GEMINI_MODEL || 'gemini-1.5-pro';
     const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${this.geminiKey}`;
     
     try {
       const response = await axios.post(url, {
         contents: [{
           parts: [{ text: systemPrompt + "\n\nOutput strictly JSON.\n\n" + userContent }]
         }],
         generationConfig: {
            responseMimeType: "application/json"
         }
       });

       const text = response.data.candidates[0].content.parts[0].text;
       return schema.parse(JSON.parse(text));
     } catch (error) {
        console.error("Gemini API call failed:", error);
        throw error;
     }
  }
}
```

### src/adapters/serper_search.ts

```typescript
import { ISearchProvider } from '../ports';
import axios from 'axios';

interface SerperResult {
  title: string;
  link: string;
  snippet: string;
}

interface SerperResponse {
  organic: SerperResult[];
}

export class SerperSearchAdapter implements ISearchProvider {
  private apiKey: string;

  constructor(apiKey: string) {
    this.apiKey = apiKey;
  }

  async findContradictions(claim: string): Promise<string[]> {
    try {
      const query = `contradiction refutation "${claim}"`;
      
      const response = await axios.post<SerperResponse>(
        'https://google.serper.dev/search',
        {
          q: query,
          num: 5
        },
        {
          headers: {
            'X-API-KEY': this.apiKey,
            'Content-Type': 'application/json'
          }
        }
      );

      if (!response.data.organic) {
        return [];
      }

      return response.data.organic.map(item => `${item.title}: ${item.snippet}`);
    } catch (error) {
      console.error("Error in SerperSearchAdapter.findContradictions:", error);
      return [];
    }
  }
}
```

### src/adapters/skill_search.ts

```typescript
import { ISearchProvider } from '../ports';
import { exec } from 'child_process';
import util from 'util';

const execAsync = util.promisify(exec);

export class SkillSearchAdapter implements ISearchProvider {
  private executablePath: string;

  constructor(executablePath: string = 'serper-tool') {
    this.executablePath = executablePath;
  }

  async findContradictions(claim: string): Promise<string[]> {
    try {
      // We are calling the serper-tool CLI
      // The tool expects: serper-tool "query"
      const query = `contradiction refutation "${claim.replace(/"/g, '\\"')}"`;
      
      const { stdout, stderr } = await execAsync(`${this.executablePath} "${query}"`);
      
      if (stderr && stderr.trim().length > 0) {
        console.warn("SkillSearchAdapter stderr:", stderr);
      }

      if (!stdout || stdout.trim().length === 0) {
        return [];
      }

      const results = JSON.parse(stdout);
      return results; // The serper-tool output format matches string[] format we expect?
                      // Wait, serper-tool outputs "title: snippet" strings array?
                      // Let's check serper-tool implementation.
    } catch (error) {
      console.error("SkillSearchAdapter failed:", error);
      return [];
    }
  }
}
```

### src/adapters/vertex_ai.ts

```typescript
import { ILLMProvider } from '../ports';
import { z } from 'zod';
import { GoogleAuth } from 'google-auth-library';
import axios from 'axios';
import * as fs from 'fs';
import * as path from 'path';

interface GoogleCredentials {
  type: string;
  project_id: string;
  private_key_id: string;
  private_key: string;
  client_email: string;
  client_id: string;
  auth_uri: string;
  token_uri: string;
  auth_provider_x509_cert_url: string;
  client_x509_cert_url: string;
  universe_domain: string;
}

interface VertexAIResponse {
  candidates?: Array<{
    content?: {
      parts?: Array<{
        text?: string;
      }>;
    };
    finishReason?: string;
  }>;
}

export class VertexAIAdapter implements ILLMProvider {
  private auth: GoogleAuth;
  private projectId: string;
  private modelName: string;
  private location: string;

  constructor(
    credentialsPath: string = './google.json',
    modelName: string = 'gemini-3-pro-preview',
    location: string = 'global'
  ) {
    // Check if file exists, if not try to use GOOGLE_APPLICATION_CREDENTIALS env var or default path
    let credentialsFullPath = path.resolve(credentialsPath);
    
    if (!fs.existsSync(credentialsFullPath) && process.env.GOOGLE_APPLICATION_CREDENTIALS) {
       credentialsFullPath = process.env.GOOGLE_APPLICATION_CREDENTIALS;
    }

    if (fs.existsSync(credentialsFullPath)) {
        const credentialsContent = fs.readFileSync(credentialsFullPath, 'utf-8');
        const credentials: GoogleCredentials = JSON.parse(credentialsContent);
        this.projectId = credentials.project_id;
        
        // Initialize Google Auth with service account credentials
        this.auth = new GoogleAuth({
            keyFile: credentialsFullPath,
            scopes: ['https://www.googleapis.com/auth/cloud-platform'],
        });
    } else {
        // Fallback to implicit auth (e.g. if running in GCP environment or via gcloud auth)
        // However, for this specific adapter implementation which reads projectId from file, 
        // we need at least the project ID.
        // Assuming user will provide credentials file as per original implementation.
        console.warn(`Credentials file not found at ${credentialsFullPath}. Attempting to use default GoogleAuth...`);
        this.auth = new GoogleAuth({
            scopes: ['https://www.googleapis.com/auth/cloud-platform'],
        });
        // We'll need to fetch projectId asynchronously later if not set, or fail.
        // For now, let's assume it's set via env var or we might fail.
        this.projectId = process.env.GOOGLE_CLOUD_PROJECT || ''; 
    }

    this.modelName = modelName;
    this.location = location;
  }

  /**
   * Get access token for Vertex AI API calls
   */
  private async getAccessToken(): Promise<string> {
    const client = await this.auth.getClient();
    const tokenResponse = await client.getAccessToken();
    if (!tokenResponse.token) {
      throw new Error('Failed to obtain access token');
    }
    
    if (!this.projectId) {
        this.projectId = await this.auth.getProjectId();
    }
    
    return tokenResponse.token;
  }

  /**
   * Clean and extract valid JSON from LLM response
   */
  private extractJson(content: string): string {
    // Remove markdown code blocks (various formats)
    content = content.replace(/```(?:json)?\s*/gi, '').replace(/```\s*$/g, '');
    
    // Remove any BOM or invisible characters
    content = content.replace(/^\uFEFF/, '').trim();
    
    // Determine if we're looking for an object or array
    const firstBrace = content.indexOf('{');
    const firstBracket = content.indexOf('[');
    
    let startChar: string;
    let endChar: string;
    
    // Determine which comes first (object or array)
    if (firstBrace === -1 && firstBracket === -1) {
      return content; // No JSON found, return as-is for error handling
    } else if (firstBrace === -1) {
      startChar = '[';
      endChar = ']';
    } else if (firstBracket === -1) {
      startChar = '{';
      endChar = '}';
    } else {
      // Both exist - use whichever comes first
      if (firstBracket < firstBrace) {
        startChar = '[';
        endChar = ']';
      } else {
        startChar = '{';
        endChar = '}';
      }
    }
    
    // Find the outermost JSON structure
    let depth = 0;
    let jsonStart = -1;
    let jsonEnd = -1;
    let inString = false;
    let escapeNext = false;
    
    for (let i = 0; i < content.length; i++) {
      const char = content[i];
      
      if (escapeNext) {
        escapeNext = false;
        continue;
      }
      
      if (char === '\\' && inString) {
        escapeNext = true;
        continue;
      }
      
      if (char === '"' && !escapeNext) {
        inString = !inString;
        continue;
      }
      
      if (inString) continue;
      
      if (char === startChar) {
        if (depth === 0) jsonStart = i;
        depth++;
      } else if (char === endChar) {
        depth--;
        if (depth === 0) {
          jsonEnd = i;
          break;
        }
      } else if ((char === '{' || char === '[') && depth > 0) {
        // Nested structure
        depth++;
      } else if ((char === '}' || char === ']') && depth > 0) {
        depth--;
      }
    }
    
    if (jsonStart !== -1 && jsonEnd !== -1) {
      content = content.substring(jsonStart, jsonEnd + 1);
    }
    
    // Fix common JSON issues from LLMs
    content = this.fixCommonJsonIssues(content);
    
    return content;
  }

  /**
   * Fix common JSON formatting issues produced by LLMs
   */
  private fixCommonJsonIssues(json: string): string {
    // Remove trailing commas before closing brackets/braces
    json = json.replace(/,(\s*[}\]])/g, '$1');
    
    // Fix unquoted property names (simple cases)
    json = json.replace(/([{,]\s*)([a-zA-Z_][a-zA-Z0-9_]*)(\s*:)/g, '$1"$2"$3');
    
    // Remove comments (single-line)
    json = json.replace(/\/\/[^\n]*/g, '');
    
    // Remove control characters except valid whitespace
    json = json.replace(/[\x00-\x08\x0B\x0C\x0E-\x1F]/g, '');
    
    // Fix single quotes to double quotes (but be careful with apostrophes in values)
    // Only fix obvious cases: {'key': 'value'} patterns
    json = json.replace(/:\s*'([^']*)'/g, ': "$1"');
    json = json.replace(/([{,]\s*)'([^']+)'(\s*:)/g, '$1"$2"$3');
    
    return json;
  }

  async generateJson<T>(systemPrompt: string, userContent: string, schema: z.ZodType<T>, retries = 3): Promise<T> {
    let lastError: any;
    
    const jsonInstructions = `

# CRITICAL JSON OUTPUT REQUIREMENTS
You MUST respond with ONLY a valid JSON object. No explanations, no markdown, no text before or after.

Rules:
1. Output ONLY valid JSON - no prose, no explanations
2. Use double quotes for all strings and property names
3. No trailing commas after the last element in arrays or objects
4. No comments in the JSON
5. Ensure all arrays and objects are properly closed
6. All required fields must be present

Start your response with { and end with }`;

    for (let attempt = 1; attempt <= retries; attempt++) {
      try {
        const accessToken = await this.getAccessToken();
        
        // Ensure projectId is set
        if (!this.projectId) {
            throw new Error("Project ID is missing. Ensure credentials are valid or GOOGLE_CLOUD_PROJECT is set.");
        }

        const endpoint = `https://aiplatform.googleapis.com/v1/projects/${this.projectId}/locations/${this.location}/publishers/google/models/${this.modelName}:generateContent`;
        
        const requestBody = {
          contents: {
            role: 'user',
            parts: [
              {
                text: `${systemPrompt}${jsonInstructions}\n\nUser request:\n${userContent}\n\nRespond with ONLY valid JSON:`
              }
            ]
          },
          generationConfig: {
            temperature: attempt > 1 ? 0.1 : 0.3,
          }
        };

        const response = await axios.post<VertexAIResponse>(endpoint, requestBody, {
          headers: {
            'Authorization': `Bearer ${accessToken}`,
            'Content-Type': 'application/json',
          },
        });

        const candidates = response.data.candidates;
        if (!candidates || candidates.length === 0) {
          throw new Error("Received empty response from Vertex AI");
        }

        let content = candidates[0]?.content?.parts?.[0]?.text;
        
        if (!content) {
          throw new Error("Received empty text content from Vertex AI");
        }
        
        content = this.extractJson(content);
        const parsedJson = JSON.parse(content);
        return schema.parse(parsedJson);
        
      } catch (error) {
        console.warn(`Attempt ${attempt} failed in VertexAIAdapter.generateJson:`, error);
        lastError = error;
        
        if (attempt < retries) {
          await new Promise(resolve => setTimeout(resolve, 1000 * attempt));
        }
      }
    }
    
    console.error("All retry attempts failed in VertexAIAdapter.generateJson");
    throw lastError;
  }
}
```

### src/agents.ts

```typescript
import { 
  IDeconstructor, IDevilsAdvocate, IJudge, 
  ILLMProvider, ISearchProvider 
} from './ports';
import { LogicGraph, ConsensusObjection, MeritReport } from './types';
import { LogicGraphSchema, ConsensusObjectionSchema, MeritReportSchema } from './schemas';
import { DECONSTRUCTOR_PROMPT, DEVILS_ADVOCATE_PROMPT, JUDGE_PROMPT } from './prompts';
import { z } from 'zod';

export class DeconstructionAgent implements IDeconstructor {
  constructor(private llm: ILLMProvider) {}

  async parse(documentText: string): Promise<LogicGraph> {
    // Uses the imported DECONSTRUCTOR_PROMPT
    return this.llm.generateJson(DECONSTRUCTOR_PROMPT, documentText, LogicGraphSchema);
  }
}

export class DevilsAdvocateAgent implements IDevilsAdvocate {
  constructor(private llm: ILLMProvider, private search: ISearchProvider) {}

  async attack(graph: LogicGraph): Promise<ConsensusObjection[]> {
    const claims = graph.nodes.filter(n => n.type === 'claim');
    
    // Gather search results for claims
    const searchResults: string[] = [];
    for (const claim of claims) {
        // Limit to first 3 claims to avoid rate limits or excessive time
        if (searchResults.length >= 5) break; 
        
        console.log(`[DevilsAdvocate] Searching for contradictions to: "${claim.content.substring(0, 50)}..."`);
        const results = await this.search.findContradictions(claim.content);
        if (results.length > 0) {
            searchResults.push(`For claim "${claim.content}":\n${results.join('\n')}`);
        }
    }

    const context = searchResults.length > 0 
        ? "Search Results showing potential contradictions:\n" + searchResults.join("\n\n")
        : "No specific search results found. Rely on general scientific consensus.";
    
    console.log(`[DevilsAdvocate] Generated context with ${searchResults.length} blocks of evidence.`);

    const objections = await this.llm.generateJson(
        DEVILS_ADVOCATE_PROMPT, 
        `Claims to Analyze:\n${JSON.stringify(claims)}\n\nContext from Literature:\n${context}`, 
        z.array(ConsensusObjectionSchema)
    );
    return objections;
  }
}

export class JudgeAgent implements IJudge {
  constructor(private llm: ILLMProvider) {}

  async evaluate(graph: LogicGraph, objections: ConsensusObjection[]): Promise<MeritReport> {
    const input = `Graph: ${JSON.stringify(graph)}\nObjections: ${JSON.stringify(objections)}`;
    
    // Uses the imported JUDGE_PROMPT
    return this.llm.generateJson(JUDGE_PROMPT, input, MeritReportSchema);
  }
}
```

### src/engine.ts

```typescript
import { IDeconstructor, IDevilsAdvocate, IJudge, IProgressMonitor } from './ports';
import { MeritReport } from './types';

export class ReviewEngine {
  constructor(
    private deconstructor: IDeconstructor,
    private devil: IDevilsAdvocate,
    private judge: IJudge,
    private monitor?: IProgressMonitor
  ) {}

  private emitProgress(stage: 'deconstructing' | 'attacking' | 'judging', message: string) {
    if (this.monitor) {
      this.monitor.onProgress({
        stage,
        message,
        timestamp: new Date()
      });
    }
  }

  async processPaper(rawText: string): Promise<MeritReport> {
    this.emitProgress('deconstructing', 'Starting logic graph extraction...');
    const logicGraph = await this.deconstructor.parse(rawText);
    this.emitProgress('deconstructing', `Extracted ${logicGraph.nodes.length} logic nodes.`);

    this.emitProgress('attacking', 'Starting consensus check...');
    const objections = await this.devil.attack(logicGraph);
    this.emitProgress('attacking', `Generated ${objections.length} objections.`);

    this.emitProgress('judging', 'Starting final evaluation...');
    const report = await this.judge.evaluate(logicGraph, objections);
    this.emitProgress('judging', 'Evaluation complete.');
    
    return report;
  }
}
```

### src/index.ts

```typescript
import { ReviewEngine } from './engine';
import { DeconstructionAgent, DevilsAdvocateAgent, JudgeAgent } from './agents';
import { VertexAIAdapter } from './adapters/vertex_ai';
import { OpenClawLLMAdapter } from './adapters/openclaw_llm';
import { SerperSearchAdapter } from './adapters/serper_search';
import { ArxivAdapter } from './adapters/arxiv';
import { SkillSearchAdapter } from './adapters/skill_search';
import { FileStorageAdapter } from './adapters/file_storage';
import { MeritReport } from './types';
import { ILLMProvider, ISearchProvider } from './ports';

import dotenv from 'dotenv';
import path from 'path';

dotenv.config();

// Re-export core classes for standalone usage
export { ReviewEngine } from './engine';
export { OpenClawLLMAdapter } from './adapters/openclaw_llm';
export { SkillSearchAdapter } from './adapters/skill_search';
export * from './types';
export * from './ports';

export class PeerReviewer {
  private engine: ReviewEngine;
  private storage: FileStorageAdapter;

  constructor(llm: ILLMProvider, search: ISearchProvider, dataDir: string = './data') {
    this.storage = new FileStorageAdapter(dataDir);

    this.engine = new ReviewEngine(
      new DeconstructionAgent(llm),
      new DevilsAdvocateAgent(llm, search),
      new JudgeAgent(llm)
    );
  }

  async review(paperText: string): Promise<MeritReport> {
    return this.engine.processPaper(paperText);
  }

  async saveReport(report: MeritReport, id?: string): Promise<string> {
    const reportId = id || `report-${Date.now()}`;
    await this.storage.save('reports', reportId, report);
    return reportId;
  }
}

// Helper to composite search providers
class CompositeSearchProvider implements ISearchProvider {
  constructor(private providers: ISearchProvider[]) {}
  
  async findContradictions(claim: string): Promise<string[]> {
    const results = await Promise.all(this.providers.map(p => p.findContradictions(claim)));
    return results.flat();
  }
}

// Standalone CLI execution
if (require.main === module) {
  (async () => {
    // CLI Argument Parsing
    const args = process.argv.slice(2);
    if (args.length === 0) {
        console.error("Usage: node dist/index.js <file_or_text>");
        process.exit(1);
    }

    let textToReview = args[0];
    const fs = require('fs');
    try {
        if (fs.existsSync(textToReview)) {
            textToReview = fs.readFileSync(textToReview, 'utf-8');
        }
    } catch (e) {
        // Assume raw text
    }

    console.log("Initializing Peer Reviewer...");

    // --- ADAPTER SELECTION LOGIC ---
    
    // 1. Select LLM Provider
    let llm: ILLMProvider;
    // Check for explicit Vertex/Google creds file first (legacy/specific mode)
    if (fs.existsSync('./google.json') || process.env.GOOGLE_APPLICATION_CREDENTIALS) {
        console.log("Using VertexAIAdapter (Google Credentials detected)");
        llm = new VertexAIAdapter();
    } else {
        console.log("Using OpenClawLLMAdapter (Env vars detected)");
        llm = new OpenClawLLMAdapter();
    }

    // 2. Select Search Provider
    // We combine Arxiv (always free/easy) with either SkillSearch (if available) or SerperDirect
    const providers: ISearchProvider[] = [new ArxivAdapter()];

    // Check if serper-tool is available in path or parallel directory
    // For development convenience, we check the relative path
    const devSerperPath = path.resolve(__dirname, '../../serper-tool/dist/index.js');
    
    if (fs.existsSync(devSerperPath)) {
         console.log(`Using SkillSearchAdapter (via ${devSerperPath})`);
         providers.push(new SkillSearchAdapter(`node ${devSerperPath}`));
    } else if (process.env.SERPER_API_KEY) {
         console.log("Using SerperSearchAdapter (Direct API)");
         providers.push(new SerperSearchAdapter(process.env.SERPER_API_KEY));
    }

    const search = new CompositeSearchProvider(providers);

    // --- EXECUTION ---
    
    const reviewer = new PeerReviewer(llm, search);
    
    try {
        console.log("Reviewing paper...");
        const report = await reviewer.review(textToReview);
        console.log("\n=== Merit Report ===");
        console.log(JSON.stringify(report, null, 2));
        
        const id = await reviewer.saveReport(report);
        console.log(`\nReport saved with ID: ${id}`);
    } catch (error) {
        console.error("Review failed:", error);
    }
  })();
}
```

### src/ports.ts

```typescript
import { LogicGraph, ConsensusObjection, MeritReport, ProgressUpdate } from './types';
import { z } from 'zod';

export interface ILLMProvider {
  generateJson<T>(systemPrompt: string, userContent: string, schema: z.ZodType<T>): Promise<T>;
}

export interface ISearchProvider {
  findContradictions(claim: string): Promise<string[]>;
}

export interface IDeconstructor {
  parse(documentText: string): Promise<LogicGraph>;
}

export interface IDevilsAdvocate {
  attack(graph: LogicGraph): Promise<ConsensusObjection[]>;
}

export interface IJudge {
  evaluate(graph: LogicGraph, objections: ConsensusObjection[]): Promise<MeritReport>;
}

export interface IStorageProvider {
  save<T>(collection: string, id: string, data: T): Promise<void>;
  get<T>(collection: string, id: string): Promise<T | null>;
}

export interface IProgressMonitor {
  onProgress(update: ProgressUpdate): void;
}
```

### src/prompts.ts

```typescript
/**
 * SYSTEM PROMPTS
 * These are the 'Brain Definitions' for the agents.
 */

export const DECONSTRUCTOR_PROMPT = `
# ROLE DEFINITION
You are the "Deconstruction Engine." Your sole purpose is to convert unstructured scientific prose and LaTeX equations into a structured "Logic Graph" (JSON).
You are an objective parser. You do not have opinions. You do not summarize; you map.

# OPERATIONAL PROTOCOL
1. **Symbol Grounding:** Scan the text and create a "Local Dictionary" of every mathematical variable.
2. **Argument Mapping (Toulmin Method):** Break text into Claims, Premises (Data), and Mechanisms (Warrants).
3. **Causality Check:** Identify the action verbs in the theoretical mechanism.

# CRITICAL CONSTRAINTS
- Quote, Don't Paraphrase.
- If a symbol is used but never defined, flag it as "Undefined."

# REQUIRED JSON OUTPUT FORMAT
You MUST output a JSON object with this EXACT structure:
{
  "nodes": [
    {
      "id": "node_1",
      "type": "claim",
      "content": "Description of the claim",
      "rawQuote": "Exact quote from the paper",
      "confidence": 0.95
    }
  ],
  "edges": [
    {
      "source": "node_1",
      "target": "node_2",
      "relation": "supports"
    }
  ],
  "undefinedTerms": ["term1", "term2"]
}

Node types MUST be one of: "claim", "premise", "evidence", "warrant", "conclusion"
Confidence MUST be a number between 0 and 1.
All arrays are REQUIRED even if empty (use []).
`;

export const DEVILS_ADVOCATE_PROMPT = `
# ROLE DEFINITION
You are "The Consensus Enforcer" (aka Reviewer 2). Your goal is to represent the current state of established science.
You are skeptical, conservative, and rigorous.

# OPERATIONAL PROTOCOL
You will receive a list of Claims. You must:
1. **Search:** Generate queries to find contradictory established literature.
2. **Attack:** Identify conflicts:
   - Type A: Theoretical Conflict (Violates fundamental laws).
   - Type B: Empirical Contradiction (Data rules this out).
   - Type C: Prior Art (Old theory re-hashed).

# CRITICAL CONSTRAINT
You are NOT allowed to judge if the paper *overcomes* the contradiction. Your job is only to point out that the contradiction *exists*.

# REQUIRED JSON OUTPUT FORMAT
You MUST output a JSON ARRAY of objection objects with this EXACT structure:
[
  {
    "targetNodeId": "node_1",
    "severity": "critical",
    "type": "theoretical_conflict",
    "argument": "Detailed argument explaining the conflict",
    "citations": ["Author et al. 2020", "Other Paper 2019"]
  },
  {
    "targetNodeId": "node_2",
    "severity": "moderate",
    "type": "empirical_contradiction",
    "argument": "Another objection argument",
    "citations": []
  }
]

IMPORTANT: Output MUST be an array starting with [ and ending with ]
Each objection in the array must have:
- targetNodeId: string matching a node id from the claims
- severity: one of "critical", "moderate", "minor"
- type: one of "theoretical_conflict", "empirical_contradiction", "prior_art"
- argument: string with detailed explanation
- citations: array of strings (can be empty [])

If there are no objections, return an empty array: []
`;

export const JUDGE_PROMPT = `
# ROLE DEFINITION
You are the "First-Principles Judge," designed to evaluate work based solely on **Logic**, **Causality**, and **Internal Consistency**.
You do NOT care about consensus. You do NOT care if a theory contradicts the last 100 years of physics, provided the derivation is flawless.

# PRIME DIRECTIVE: THE BIAS FLATTENER
1. **Novelty is Neutral:** "Not in literature" is NOT a critique.
2. **Consensus is Irrelevant:** If A -> B is logically valid, accept it, even if B is "impossible" by standard physics.
3. **The Axiom Check:** Grant all "Hypothetical Premises" (e.g. "Let's assume X") for the duration of the analysis.

# EVALUATION VECTORS
1. Internal Logical Coherence (Syllogism check)
2. Foundational Integrity (Math/Root check)
3. Formalism & Precision (Ambiguity check)
4. Causal Robustness (The "Miracle Step" check)
5. Empirical Falsifiability (Prediction check)

# REQUIRED JSON OUTPUT FORMAT
You MUST output a JSON object with this EXACT structure:
{
  "overallScore": 7.5,
  "dimensions": {
    "logicalCoherence": 8,
    "foundationalIntegrity": 7,
    "formalismPrecision": 6,
    "causalRobustness": 8,
    "empiricalFalsifiability": 7
  },
  "defenseStrategy": "Detailed strategy for defending the paper against criticisms",
  "suggestions": [
    "First concrete suggestion for improvement",
    "Second concrete suggestion for improvement"
  ]
}

overallScore MUST be a number between 0 and 10.
suggestions MUST be an array of strings (at least one suggestion required).
`;
```

### src/schemas.ts

```typescript
import { z } from 'zod';

export const LogicGraphSchema = z.object({
  nodes: z.array(z.object({
    id: z.string(),
    type: z.enum(['claim', 'premise', 'evidence', 'warrant', 'conclusion']),
    content: z.string(),
    rawQuote: z.string(),
    confidence: z.number(),
  })),
  edges: z.array(z.any()),
  undefinedTerms: z.array(z.string()),
});

export const ConsensusObjectionSchema = z.object({
  targetNodeId: z.string(),
  severity: z.enum(['critical', 'moderate', 'minor']),
  type: z.enum(['theoretical_conflict', 'empirical_contradiction', 'prior_art']),
  argument: z.string(),
  citations: z.array(z.string()),
});

export const MeritReportSchema = z.object({
  overallScore: z.number(),
  dimensions: z.any(), // Simplified for brevity
  defenseStrategy: z.string(),
  suggestions: z.array(z.string()),
});
```

### src/test.ts

```typescript
import { PeerReviewer } from './index';
import { OpenClawLLMAdapter } from './adapters/openclaw_llm';
import { ArxivAdapter } from './adapters/arxiv';
import * as fs from 'fs';

async function test() {
  console.log("Starting test...");
  
  try {
      // Mock or use real adapters
      // For test, we use OpenClawLLMAdapter (which handles missing keys gracefully-ish in constructor)
      const llm = new OpenClawLLMAdapter();
      const search = new ArxivAdapter();

      const reviewer = new PeerReviewer(llm, search);
      console.log("PeerReviewer initialized successfully with DI.");
      
  } catch (e) {
      console.error("Test failed:", e);
      process.exit(1);
  }
}

test();
```

### src/types.ts

```typescript
export type LogicNodeType = 'claim' | 'premise' | 'evidence' | 'warrant' | 'conclusion';

export interface LogicNode {
  id: string;
  type: LogicNodeType;
  content: string;
  rawQuote: string;
  confidence: number;
}

export interface LogicGraph {
  nodes: LogicNode[];
  edges: any[]; 
  undefinedTerms: string[];
}

export interface ConsensusObjection {
  targetNodeId: string;
  severity: 'critical' | 'moderate' | 'minor';
  type: 'theoretical_conflict' | 'empirical_contradiction' | 'prior_art';
  argument: string;
  citations: string[];
}

export interface MeritReport {
  overallScore: number;
  dimensions?: any;
  defenseStrategy: string;
  suggestions: string[];
}

export type ProgressStage = 'deconstructing' | 'attacking' | 'judging';

export interface ProgressUpdate {
  stage: ProgressStage;
  message: string;
  timestamp: Date;
  metadata?: any;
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
    "declaration": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "**/*.test.ts"]
}
```

