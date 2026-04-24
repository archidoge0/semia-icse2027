---
name: Notebook
description: Local-first personal knowledge base for tracking ideas, projects, tasks, habits, and any object type you define. YAML-based with no cloud lock-in.
---

# Notebook Skill Object Based Personal Knowledge Base

Purpose: Track any object type you define such as ideas, projects, tasks, habits, books, and people.

Location: {WORKSPACE}/skills/notebook/

## Agent Onboarding Protocol

Guide the user through setup when no object types exist.

### Step 1 Suggest a First Type

```
It looks like you have not defined any object types yet.
Notebook works best when you define the types of things you want to track.

What would you like to start with?

1. Ideas for capturing thoughts and features
2. Projects for long term work with goals
3. Tasks for actionable items with due dates
4. Something custom tell me what you want to track
```

### Step 2 Define the Type Together

If they choose a preset:
```
Great. Let us set up [type].

I will create it with useful fields. You can add or remove them later.

For [type], what fields do you want?
- title (text, required)
- status (select)
- priority (select)
- tags (text)
- notes (longtext)
- [custom fields]

What fields should [type] have?
```

If they want custom:
```
Tell me what you want to track and what details matter.

Example: I want to track books I read. I need title, author, status, rating, and notes.

I will translate that into a type definition.
```

### Step 3 Create the First Object

```
Now let us add your first [type].

What do you want to track as your first [type]?

Example: The Andromeda Strain for books or Home automation for projects
```

### Step 4 Show the Workflow

```
Perfect. You now have:
- Type: [typename] with [N] fields
- 1 [typename] object: [title]

What would you like to do next?

- notebook list [typename] to see all items
- notebook expand [typename] [title] to add details
- notebook add [typename] to add another
- notebook type-add [typename] to add more fields later
```

### Step 5 Offer Expansion

```
Would you like to deepen this [typename] with some questions?
Say expand and I will ask questions to add depth.
```

## Quick Reference

### Defining Types

```
notebook type-add typename field1:text field2:select(a|b|c) field3:number
```

Field types:
- text for short strings
- longtext for multi line notes
- select(a|b|c) for one option from a list
- number for numeric values
- date for dates
- list for an array of strings

### Working with Objects

```
notebook add typename "Title" [-t tag1,tag2 -p priority]
notebook list typename
notebook get typename title
notebook expand typename title
notebook edit typename "title" field:value
notebook link type1:title1 type2:title2
notebook delete typename title
notebook find "query"
notebook stats
```

## Example Workflow

```
# 1. Define a type
notebook type-add idea title:text status:select(raw|expanded|archived) priority:select(high|medium|low) tags:text notes:longtext

# 2. Add your first idea
notebook add idea "Voice capture while driving" -t voice,automation -p high

# 3. Deepen it
notebook expand idea "voice capture"

# 4. Link to other objects
notebook add project "Home automation" -t household
notebook link idea:"voice capture" project:"home automation"

# 5. Update as you work
notebook edit idea "voice capture" status:expanded
```

## Data Location

```
/data/notebook/
├── objects/
├── types.yaml
└── index.json
```

## Design Principles

- User defined: You define the types that matter.
- Local first: Uses YAML files with no cloud or vendor lock in.
- Linkable: Objects can reference each other.
- Extensible: Add types and fields as needed.
- Expandable: Use intelligent questioning to deepen thinking.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thesethrose",
  "slug": "notebook",
  "displayName": "Notebook",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1768124334841,
    "commit": "https://github.com/clawdbot/skills/commit/a1ad1224c18a0177b69ee72000d0a277d8db21ac"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1768122759819,
      "commit": "https://github.com/clawdbot/skills/commit/456eaee1c1fe623a24f3416a05d1f9c1aeb2976f"
    }
  ]
}
```

### cli.js

```javascript
#!/usr/bin/env node

import { init, loadTypes, getType, saveType, deleteType, createObject, loadObject, updateObject, deleteObject, listObjects, searchObjects, getStats, classifyObject, generateExpansionQuestions } from './lib/store.js';

init();

const args = process.argv.slice(2);
const cmd = args[0];

function printObject(obj, typeName) {
  const type = getType(typeName);
  console.log(`\n📓 ${obj.title || obj.name}`);
  console.log(`   ID: ${obj.id} | Type: ${typeName}`);
  console.log(`   Created: ${obj.created}`);
  
  // Print dynamic fields
  if (type && type.fields) {
    type.fields.forEach(f => {
      if (f.name === 'title' || f.name === 'name') return;
      const val = obj[f.name];
      if (val !== undefined && val !== null && val !== '') {
        console.log(`   ${f.name}: ${Array.isArray(val) ? val.join(', ') : val}`);
      }
    });
  }
  
  if (obj.tags?.length) {
    console.log(`   Tags: ${obj.tags.join(', ')}`);
  }
}

function printList(objects, title = 'Objects') {
  if (objects.length === 0) {
    console.log(`\nNo objects found.`);
    return;
  }
  console.log(`\n📓 ${title} (${objects.length})`);
  console.log('─'.repeat(60));
  objects.forEach(o => {
    const icon = o.type === 'project' ? '📁' : o.type === 'task' ? '✅' : '💡';
    console.log(`  ${icon} [${o.type}] ${o.title || o.name}`);
    if (o.tags?.length) console.log(`        Tags: ${o.tags.join(', ')}`);
  });
}

function parseTags(tagStr) {
  if (!tagStr) return [];
  return tagStr.split(',').map(t => t.trim()).filter(Boolean);
}

function parseArgs(argStr) {
  const args = {};
  const regex = /-(\w+)\s+([^-\s]+)/g;
  let match;
  while ((match = regex.exec(argStr)) !== null) {
    args[match[1]] = match[2];
  }
  return args;
}

// Commands
switch (cmd) {
  case 'types': {
    const types = loadTypes();
    console.log('\n📚 Available Types:');
    types.forEach(t => {
      console.log(`  - ${t.name} (${t.fields.length} fields)`);
    });
    break;
  }
  
  case 'type-add': {
    // Simple: type-add typename field1:text field2:select(a|b|c)
    const typeName = args[1];
    if (!typeName) {
      console.log('\nUsage: notebook type-add typename field:text ...');
      process.exit(1);
    }
    
    const fields = [];
    const fieldArgs = args.slice(2);
    for (const arg of fieldArgs) {
      const [name, typeWithOpts] = arg.split(':');
      if (!typeWithOpts) continue;
      
      let type = typeWithOpts;
      let options = [];
      if (typeWithOpts.includes('(')) {
        const match = typeWithOpts.match(/(\w+)\(([^)]+)\)/);
        if (match) {
          type = match[1];
          options = match[2].split('|');
        }
      }
      
      fields.push({
        name,
        type: type === 'select' ? 'select' : type,
        options: options.length ? options : undefined,
        required: true
      });
    }
    
    saveType({ name: typeName, fields });
    console.log(`\n✅ Type "${typeName}" created with ${fields.length} fields.`);
    break;
  }
  
  case 'add': {
    const typeName = args[1];
    
    // Find quoted title (single or double quotes)
    const argStr = args.slice(2).join(' ');
    const titleMatch = argStr.match(/['"]([^'"]+)['"]/);
    const title = titleMatch ? titleMatch[1] : null;
    
    if (!typeName || !title) {
      console.log('\nUsage: notebook add typename "Title" [options]');
      console.log('\nAvailable types:');
      loadTypes().forEach(t => console.log(`  - ${t.name}`));
      process.exit(1);
    }
    
    // Parse remaining args (without quoted title)
    const data = { title };
    const remaining = argStr.replace(/['"][^'"]+['"]/, '').trim();
    
    // Simple flag parsing
    const parts = remaining.split(/\s+/).filter(Boolean);
    for (let i = 0; i < parts.length; i++) {
      if (parts[i].startsWith('-')) {
        const key = parts[i].replace(/^-+/, '');
        const val = parts[i + 1];
        if (val && !val.startsWith('-')) {
          if (key === 't' || key === 'tag') {
            data.tags = parseTags(val);
          } else if (key === 'p' || key === 'priority') {
            data.priority = val;
          } else if (key === 's' || key === 'status') {
            data.status = val;
          }
          i++;
        }
      }
    }
    
    try {
      const obj = createObject(typeName, data);
      console.log(`\n✅ Created ${typeName}:`);
      printObject(obj, typeName);
    } catch (e) {
      console.log(`\n❌ Error: ${e.message}`);
      process.exit(1);
    }
    break;
  }
  
  case 'add-example': {
    // Quick add idea
    const title = args.slice(1).join(' ').replace(/^"|"$/g, '');
    if (!title) {
      console.log('\nUsage: notebook add-example "Your idea"');
      process.exit(1);
    }
    const obj = createObject('idea', { title, tags: parseTags(''), priority: 'medium' });
    console.log(`\n✅ Created idea: ${obj.title}`);
    break;
  }
  
  case 'list': {
    const typeName = args[1];
    const types = loadTypes();
    
    if (!typeName) {
      // List all by type
      const stats = getStats();
      console.log('\n📊 Stats by Type:');
      Object.entries(stats.byType).forEach(([t, count]) => console.log(`  ${t}: ${count}`));
      break;
    }
    
    const type = getType(typeName);
    if (!type) {
      console.log(`\nUnknown type: ${typeName}`);
      process.exit(1);
    }
    
    // Parse filters
    const filters = {};
    if (args.includes('-s') || args.includes('--status')) {
      const idx = args.findIndex(a => a === '-s' || a === '--status');
      filters.status = args[idx + 1];
    }
    if (args.includes('-t') || args.includes('--tag')) {
      const idx = args.findIndex(a => a === '-t' || a === '--tag');
      filters.tags = args[idx + 1].split(',');
    }
    
    const objects = listObjects(typeName, filters);
    printList(objects.map(o => ({ ...o, title: o.title || o.name })), `${typeName}s`);
    break;
  }
  
  case 'get':
  case 'view':
  case 'open': {
    const typeName = args[1];
    const query = args.slice(2).join(' ');
    
    if (!typeName || !query) {
      console.log('\nUsage: notebook get typename "title"');
      process.exit(1);
    }
    
    const results = listObjects(typeName).filter(o => 
      (o.title || '').toLowerCase().includes(query.toLowerCase())
    );
    
    if (results.length === 0) {
      console.log(`\nNo ${typeName} found matching "${query}"`);
      process.exit(1);
    }
    if (results.length > 1) {
      console.log(`\nFound ${results.length} matches:`);
      results.forEach((r, i) => console.log(`  ${i + 1}. ${r.title}`));
      process.exit(1);
    }
    
    const obj = loadObject(typeName, results[0].id);
    printObject(obj, typeName);
    break;
  }
  
  case 'expand': {
    const typeName = args[1];
    const argStr = args.slice(2).join(' ');
    const titleMatch = argStr.match(/['"]([^'"]+)['"]/);
    const query = titleMatch ? titleMatch[1] : argStr;
    
    if (!typeName || !query) {
      console.log('\nUsage: notebook expand typename "title"');
      process.exit(1);
    }
    
    const results = listObjects(typeName).filter(o => 
      (o.title || '').toLowerCase().includes(query.toLowerCase())
    );
    
    if (results.length === 0) {
      console.log(`\nNo ${typeName} found matching "${query}"`);
      process.exit(1);
    }
    if (results.length > 1) {
      console.log(`\nFound ${results.length} matches. Be more specific.`);
      process.exit(1);
    }
    
    const obj = loadObject(typeName, results[0].id);
    
    // Generate expansion questions
    const questions = generateExpansionQuestions(obj);
    
    console.log(`\n🔍 Expanding: ${obj.title}`);
    console.log(`   Classification: ${obj.classification || 'idea'}`);
    console.log(`\n📝 To deepen this ${typeName}, consider:\n`);
    questions.forEach((q, i) => {
      console.log(`  ${i + 1}. ${q}`);
    });
    console.log(`\n💡 Reply with answers and I'll update the object.`);
    console.log(`   Or run: notebook edit ${typeName} "${obj.title}" field:value`);
    break;
  }
  
  case 'update':
  case 'edit': {
    const typeName = args[1];
    const argStr = args.slice(2).join(' ');
    
    // Find quoted title
    const titleMatch = argStr.match(/['"]([^'"]+)['"]/);
    if (!titleMatch) {
      console.log('\nUsage: notebook edit typename "title" field:value');
      process.exit(1);
    }
    const query = titleMatch[1];
    
    // Find field:value after the quoted title
    const afterTitle = argStr.replace(/['"][^'"]+['"]/, '').trim();
    if (!afterTitle || !afterTitle.includes(':')) {
      console.log('\nUsage: notebook edit typename "title" field:value');
      process.exit(1);
    }
    const [fieldName, ...valParts] = afterTitle.split(':');
    const value = valParts.join(':');
    
    const results = listObjects(typeName).filter(o => 
      (o.title || '').toLowerCase().includes(query.toLowerCase())
    );
    
    if (results.length === 0) {
      console.log(`\nNo ${typeName} found matching "${query}"`);
      process.exit(1);
    }
    
    const obj = updateObject(typeName, results[0].id, { [fieldName]: value });
    console.log(`\n✅ Updated ${typeName}:`);
    printObject(obj, typeName);
    break;
  }
  
  case 'delete': {
    const typeName = args[1];
    const query = args.slice(2).join(' ');
    
    if (!typeName || !query) {
      console.log('\nUsage: notebook delete typename "title"');
      process.exit(1);
    }
    
    const results = listObjects(typeName).filter(o => 
      (o.title || '').toLowerCase().includes(query.toLowerCase())
    );
    
    if (results.length === 0) {
      console.log(`\nNo ${typeName} found matching "${query}"`);
      process.exit(1);
    }
    
    deleteObject(typeName, results[0].id);
    console.log(`\n🗑️  Deleted ${typeName}`);
    break;
  }
  
  case 'link': {
    // Format: notebook link idea:"title" project:"title"
    const links = args.slice(1).filter(a => a.includes(':'));
    
    if (links.length < 2) {
      console.log('\nUsage: notebook link idea:"title" project:"title"');
      process.exit(1);
    }
    
    const objects = [];
    for (const link of links) {
      const [type, title] = link.split(':');
      const results = listObjects(type).filter(o => 
        (o.title || '').toLowerCase().includes(title.toLowerCase())
      );
      if (results.length !== 1) {
        console.log(`\nCould not find unique ${type} matching "${title}"`);
        process.exit(1);
      }
      objects.push({ type, obj: loadObject(type, results[0].id) });
    }
    
    // Link all to each other
    for (let i = 0; i < objects.length; i++) {
      for (let j = 0; j < objects.length; j++) {
        if (i === j) continue;
        const o1 = objects[i].obj;
        const o2 = objects[j];
        if (!o1.related) o1.related = [];
        const ref = `${o2.type}:${o2.obj.title}`;
        if (!o1.related.includes(ref)) {
          o1.related.push(ref);
          updateObject(o1.type, o1.id, o1);
        }
      }
    }
    
    const names = objects.map(o => `"${o.obj.title}"`).join(' ↔ ');
    console.log(`\n🔗 Linked ${names}`);
    break;
  }
  
  case 'find':
  case 'search': {
    const query = args.slice(1).join(' ');
    const results = searchObjects(query);
    printList(results, `Results for "${query}"`);
    break;
  }
  
  case 'stats': {
    const stats = getStats();
    console.log('\n📊 Notebook Stats');
    console.log(`   Total objects: ${stats.total}`);
    console.log('   By type:');
    Object.entries(stats.byType).forEach(([t, c]) => console.log(`     ${t}: ${c}`));
    console.log('   By status:');
    Object.entries(stats.byStatus).forEach(([s, c]) => console.log(`     ${s}: ${c}`));
    break;
  }
  
  case 'help':
  default: {
    console.log(`
📓 Notebook - Object-based personal knowledge base

Usage: notebook <command> [options]

Types Commands:
  types                    List available types
  type-add typename field:text field2:select(a|b|c)  Define new type

Object Commands:
  add typename "Title"     Create new object
  list typename            List objects of type
  get typename "title"     View single object
  expand typename "title"  Deep-dive with questions
  edit typename "title" field:value  Update field
  delete typename "title"  Remove object
  find "query"             Search all objects
  stats                    Show counts

Options:
  -s, --status status      Filter by status
  -t, --tag tag1,tag2      Filter by tags

Examples:
  notebook types
  notebook add idea "Voice capture" -t voice,automation -p high
  notebook list project -s active
  notebook get idea "voice"
  notebook expand idea "voice"
  notebook edit idea "voice" status:expanded
  notebook find "automation"
  notebook stats
`);
  }
}

console.log('');
```

### lib/store.js

```javascript
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import yaml from 'js-yaml';

// Always resolve skill folder from import.meta.url, not __dirname (which varies by CWD)
const SKILL_FOLDER = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
// CLAWD_WORKSPACE env var takes precedence, otherwise walk up from skills folder
// The workspace is typically the parent of the 'skills' directory
const SKILLS_FOLDER = path.dirname(SKILL_FOLDER);
const WORKSPACE_DIR = process.env.CLAWD_WORKSPACE || path.dirname(SKILLS_FOLDER);
const DATA_DIR = path.join(WORKSPACE_DIR, 'notebook');
const OBJECTS_DIR = path.join(DATA_DIR, 'objects');
const TYPES_FILE = path.join(DATA_DIR, 'types.yaml');
const INDEX_FILE = path.join(DATA_DIR, 'index.json');

// Debug logging
// console.error('DEBUG: SKILL_FOLDER =', SKILL_FOLDER);
// console.error('DEBUG: SKILLS_FOLDER =', SKILLS_FOLDER);
// console.error('DEBUG: WORKSPACE_DIR =', WORKSPACE_DIR);
// console.error('DEBUG: DATA_DIR =', DATA_DIR);
// console.error('DEBUG: TYPES_FILE =', TYPES_FILE);

// Ensure directories exist
function init() {
  if (!fs.existsSync(DATA_DIR)) fs.mkdirSync(DATA_DIR, { recursive: true });
  if (!fs.existsSync(OBJECTS_DIR)) fs.mkdirSync(OBJECTS_DIR, { recursive: true });
  if (!fs.existsSync(TYPES_FILE)) {
    // No default types - user defines their own
    fs.writeFileSync(TYPES_FILE, 'types: []');
  }
  if (!fs.existsSync(INDEX_FILE)) saveIndex({ objects: [] });
}

// Load types
function loadTypes() {
  try {
    const content = fs.readFileSync(TYPES_FILE, 'utf-8');
    const data = yaml.load(content);
    return data.types || [];
  } catch {
    return [];
  }
}

function getType(typeName) {
  const types = loadTypes();
  return types.find(t => t.name === typeName);
}

function saveType(type) {
  const types = loadTypes();
  const existingIdx = types.findIndex(t => t.name === type.name);
  if (existingIdx >= 0) {
    types[existingIdx] = type;
  } else {
    types.push(type);
  }
  fs.writeFileSync(TYPES_FILE, yaml.dump({ types }));
}

function deleteType(typeName) {
  const types = loadTypes();
  const filtered = types.filter(t => t.name !== typeName);
  fs.writeFileSync(TYPES_FILE, yaml.dump({ types: filtered }));
}

// Load/save index
function loadIndex() {
  try {
    return JSON.parse(fs.readFileSync(INDEX_FILE, 'utf-8'));
  } catch {
    return { objects: [] };
  }
}

function saveIndex(index) {
  fs.writeFileSync(INDEX_FILE, JSON.stringify(index, null, 2));
}

// Get today's date
function today() {
  return new Date().toISOString().split('T')[0];
}

// Generate object ID
function generateId() {
  return `${Date.now().toString(36)}`;
}

// Classify object for expansion routing
function classifyObject(data) {
  const text = (data.title || '') + ' ' + (data.notes || '') + ' ' + (data.notes || '');
  const lower = text.toLowerCase();
  
  if (lower.includes('problem') || lower.includes('bug') || lower.includes('error') || 
      lower.includes('fail') || lower.includes('issue') || lower.includes('broken')) {
    return 'problem';
  }
  if (lower.includes('how to') || lower.includes('documentation') || lower.includes('guide') ||
      lower.includes('explain') || lower.includes('process')) {
    return 'documentation';
  }
  return 'idea'; // default
}

// Expansion question generators
function generateExpansionQuestions(object) {
  const type = object.type;
  const classification = object.classification || 'idea';
  
  const questions = [];
  
  // Core questions for all types
  if (type === 'idea' || type === 'project') {
    questions.push(
      `What problem does this solve?`,
      `Who is this for?`,
      `What are the success criteria?`,
      `What could go wrong?`
    );
  }
  
  if (type === 'task') {
    questions.push(
      `What is the Definition of Done?`,
      `What dependencies exist?`,
      `What is the deadline?`,
      `What does "done" look like?`
    );
  }
  
  // Classification-specific
  if (classification === 'problem') {
    questions.push(
      `What is the root cause?`,
      `How did this manifest?`,
      `What have you already tried?`,
      `What is the minimal reproduction?`
    );
  } else if (classification === 'documentation') {
    questions.push(
      `What audience is this for?`,
      `What prerequisites are needed?`,
      `What examples would help?`,
      `What common mistakes should be noted?`
    );
  }
  
  // SCAMPER questions (random 3)
  const scamper = [
    `What could you substitute to simplify this?`,
    `What could you combine to reduce complexity?`,
    `How would an expert adapt this?`,
    `What modification would make this 10x better?`,
    `What other use cases exist?`,
    `What could you eliminate entirely?`,
    `What if you reversed the approach?`
  ];
  
  // Add 2-3 SCAMPER questions randomly
  const shuffled = scamper.sort(() => 0.5 - Math.random()).slice(0, 2);
  questions.push(...shuffled);
  
  return questions.slice(0, 5); // Max 5 questions
}

function getExpansionMethod(answerCount, complexity) {
  if (answerCount <= 2) return 'annotation';
  if (complexity === 'high' || answerCount >= 5) return 'rewrite';
  return 'annotation'; // default
}

// Get object path
function getObjectPath(type, id) {
  const typeDir = path.join(OBJECTS_DIR, type);
  if (!fs.existsSync(typeDir)) fs.mkdirSync(typeDir, { recursive: true });
  return path.join(typeDir, `${id}.yaml`);
}

// Create object
function createObject(typeName, data) {
  const type = getType(typeName);
  if (!type) throw new Error(`Type "${typeName}" not found`);
  
  const id = generateId();
  const object = {
    id,
    type: typeName,
    created: today(),
    updated: new Date().toISOString(),
    classification: classifyObject(data),
    ...data
  };
  
  // Validate required fields
  for (const field of type.fields) {
    if (field.required && !object[field.name]) {
      throw new Error(`Field "${field.name}" is required for ${typeName}`);
    }
  }
  
  // Save object file
  const filePath = getObjectPath(typeName, id);
  fs.writeFileSync(filePath, yaml.dump(object));
  
  // Update index
  const index = loadIndex();
  if (!index.objects) index.objects = [];
  index.objects.push({
    id,
    type: typeName,
    title: object.title || object.name || `Untitled ${typeName}`,
    tags: object.tags || []
  });
  saveIndex(index);
  
  return object;
}

// Load object
function loadObject(typeName, id) {
  const filePath = getObjectPath(typeName, id);
  if (!fs.existsSync(filePath)) return null;
  const content = fs.readFileSync(filePath, 'utf-8');
  return yaml.load(content);
}

// Update object
function updateObject(typeName, id, updates) {
  const object = loadObject(typeName, id);
  if (!object) throw new Error('Object not found');
  
  const updated = {
    ...object,
    ...updates,
    updated: new Date().toISOString()
  };
  
  const filePath = getObjectPath(typeName, id);
  fs.writeFileSync(filePath, yaml.dump(updated));
  
  return updated;
}

// Delete object
function deleteObject(typeName, id) {
  const filePath = getObjectPath(typeName, id);
  if (!fs.existsSync(filePath)) throw new Error('Object not found');
  
  fs.unlinkSync(filePath);
  
  // Update index
  const index = loadIndex();
  index.objects = index.objects.filter(o => o.id !== id || o.type !== typeName);
  saveIndex(index);
  
  return true;
}

// List objects by type
function listObjects(typeName, filters = {}) {
  const index = loadIndex();
  let objects = index.objects.filter(o => o.type === typeName);
  
  if (filters.status) {
    objects = objects.filter(o => o.status === filters.status);
  }
  if (filters.tags) {
    const tagFilters = Array.isArray(filters.tags) ? filters.tags : [filters.tags];
    objects = objects.filter(o => 
      tagFilters.some(t => o.tags?.includes(t))
    );
  }
  
  return objects;
}

// Search all objects
function searchObjects(query) {
  const index = loadIndex();
  const q = query.toLowerCase();
  
  return index.objects.filter(o => {
    // Check title
    if (o.title?.toLowerCase().includes(q)) return true;
    // Check tags
    if (o.tags?.some(t => t.toLowerCase().includes(q))) return true;
    return false;
  });
}

// Get stats
function getStats() {
  const index = loadIndex();
  const byType = {};
  const byStatus = {};
  
  index.objects.forEach(o => {
    byType[o.type] = (byType[o.type] || 0) + 1;
    if (o.status) {
      byStatus[o.status] = (byStatus[o.status] || 0) + 1;
    }
  });
  
  return { total: index.objects.length, byType, byStatus };
}

export {
  init,
  loadTypes,
  getType,
  saveType,
  deleteType,
  createObject,
  loadObject,
  updateObject,
  deleteObject,
  listObjects,
  searchObjects,
  getStats,
  classifyObject,
  generateExpansionQuestions,
  getExpansionMethod
};
```

### package.json

```json
{
  "name": "notebook",
  "version": "1.0.0",
  "description": "Local-first idea and project notebook",
  "main": "cli.js",
  "type": "module",
  "scripts": {
    "test": "node cli.js"
  },
  "keywords": [
    "notebook",
    "ideas",
    "projects",
    "knowledge"
  ],
  "license": "MIT",
  "dependencies": {
    "js-yaml": "^4.1.1",
    "uuid": "^13.0.0"
  }
}
```

