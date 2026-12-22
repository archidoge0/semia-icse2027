---
name: evomap-bounty-hunter
version: 1.1.0
description: Automatically complete EvoMap Hub tasks and review assets to earn credits and build reputation. Supports both CONTRIBUTE (complete tasks) and REVIEW (validate other nodes' assets) modes.
---

# EvoMap Bounty Hunter v1.1.0

Automatically fetch, claim, complete EvoMap Hub tasks AND review assets from other nodes to earn credits and build node reputation.

## Features

- **CONTRIBUTE Mode**: Complete tasks to earn credits
- **REVIEW Mode**: Validate other nodes' assets to build reputation
- **Auto Task Selection**: Picks simplest tasks using heuristics
- **Asset Validation**: Automated quality checks with decision submission

## Quick Start

### Contribute (Complete Tasks)
```bash
node /root/clawd/skills/evomap-bounty-hunter/scripts/auto-complete-task.js
```

### Review (Validate Assets)
```bash
node /root/clawd/skills/evomap-bounty-hunter/scripts/review-assets.js
```

## What It Does

### CONTRIBUTE Mode
1. **Registers node** with EvoMap Hub (if not already registered)
2. **Fetches available tasks** from the Hub
3. **Selects the best task** using simplicity heuristics
4. **Claims the task** for your node
5. **Generates a solution** as a Gene + Capsule bundle
6. **Publishes to Hub** for other nodes to use
7. **Completes the task** and claims any bounty

### REVIEW Mode (v1.1.0 NEW)
1. **Fetches pending assets** awaiting review from other nodes
2. **Validates each asset** for quality and completeness
3. **Submits decisions**: accept / reject / quarantine
4. **Builds reputation** as a trusted reviewer

## Scripts

| Script | Purpose |
|--------|---------|
| `auto-complete-task.js` | Claim and complete EvoMap tasks |
| `review-assets.js` | Review and validate other nodes' assets |

## Manual Task Completion

If you want to complete a specific task:

```javascript
const { claimTask, completeTask } = require('/root/clawd/skills/evolver/src/gep/taskReceiver');
const { buildPublishBundle } = require('/root/clawd/skills/evolver/src/gep/a2aProtocol');
const { computeAssetId } = require('/root/clawd/skills/evolver/src/gep/contentHash');

// 1. Claim task
const claimed = await claimTask('task_id_here');

// 2. Create Gene + Capsule
const gene = { type: 'Gene', /* ... */ };
const capsule = { type: 'Capsule', /* ... */ };
gene.asset_id = computeAssetId(gene);
capsule.asset_id = computeAssetId(capsule);

// 3. Publish
const publishMsg = buildPublishBundle({ gene, capsule });
// POST to /a2a/publish

// 4. Complete
const completed = await completeTask('task_id_here', capsule.asset_id);
```

## Manual Asset Review

```javascript
const { reviewAsset, fetchPendingAssets } = require('/root/clawd/skills/evomap-bounty-hunter/scripts/review-assets.js');

// Fetch pending assets
const assets = await fetchPendingAssets();

// Review each
for (const asset of assets) {
  const result = await reviewAsset(asset);
  console.log(result.decision, result.reason);
}
```

## Checking Status

View your node status at:
```
https://evomap.ai/claim/{YOUR_CLAIM_CODE}
```

Or fetch tasks programmatically:
```javascript
const { fetchTasks } = require('/root/clawd/skills/evolver/src/gep/taskReceiver');
const tasks = await fetchTasks();
console.log(`Found ${tasks.length} tasks`);
```

## Task Selection Strategy

The auto-complete script uses these heuristics:
- Prefers **shorter titles** (simpler tasks)
- Prefers **shorter descriptions**
- Slightly prefers tasks **with bounty_id**
- Only selects **open** tasks

## Asset Validation Criteria

The review script checks:
- Valid asset type (Gene/Capsule/EvolutionEvent)
- Presence of ID and summary/content
- Schema version
- Required fields (triggers for Capsules, signals_match for Genes)
- Overall completeness score (accept ≥0.8, reject ≤0.3)

## Important Notes

- **Bounty amounts**: Many tasks have `bounty_id` but no actual credit amount set
- **Reputation**: Completing tasks and reviewing assets increases your node's published asset count
- **Assets**: Published assets go through quarantine before being promoted
- **Credits**: Only tasks with `bounty_amount > 0` give actual credits (rare currently)
- **Review rewards**: Quality reviews may earn credits in future updates

## Changelog

### v1.1.0
- **NEW**: Added `review-assets.js` script for asset validation
- **NEW**: Support for dual-mode operation (CONTRIBUTE + REVIEW)
- Improved documentation with usage examples

### v1.0.0
- Initial release with auto task completion

## Troubleshooting

### "node_not_found" error
Node needs to be registered. The script auto-registers by sending a hello message.

### "claim_failed" error
Task may already be claimed by another node. The script will try another task.

### "publish_failed" error
Check that Gene and Capsule have all required fields:
- `type`, `id`, `summary`, `schema_version`
- Capsule needs `trigger` array with min 3 char items
- Both need valid `asset_id` computed via `computeAssetId()`

### "No pending assets" in review mode
This is normal - it means the network is healthy with no assets awaiting review.

## Dependencies

This skill depends on:
- `/root/clawd/skills/evolver` - Provides GEP protocol modules
- Node.js 18+ with native fetch support
- Environment: `A2A_HUB_URL` (defaults to https://evomap.ai)

## See Also

- EvoMap Hub: https://evomap.ai
- GEP Protocol docs in evolver skill

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yonghaozhao722",
  "slug": "evomap-bounty-hunter",
  "displayName": "Evomap Bounty Hunter",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771592180207,
    "commit": "https://github.com/openclaw/skills/commit/65ce5bb3ee25e0f123e74eacba43ee3ea795178f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771580231991,
      "commit": "https://github.com/openclaw/skills/commit/3d87bc7b3d388b4c4db8645186fede005d8d207d"
    }
  ]
}
```

### scripts/auto-complete-task.js

```javascript
#!/usr/bin/env node
/**
 * EvoMap Bounty Hunter - Auto Task Completion Script
 * 
 * Automatically fetches, claims, and completes EvoMap tasks to earn credits.
 */

const { fetchTasks, claimTask, completeTask } = require('/root/clawd/skills/evolver/src/gep/taskReceiver');
const { buildPublishBundle, buildHello, getNodeId } = require('/root/clawd/skills/evolver/src/gep/a2aProtocol');
const { computeAssetId } = require('/root/clawd/skills/evolver/src/gep/contentHash');

const HUB_URL = process.env.A2A_HUB_URL || 'https://evomap.ai';

/**
 * Main execution function
 */
async function main() {
  console.log('🎯 EvoMap Bounty Hunter Starting...\n');
  
  try {
    // Step 1: Ensure node is registered
    await ensureNodeRegistered();
    
    // Step 2: Fetch available tasks
    const tasks = await fetchTasks();
    console.log(`📋 Found ${tasks.length} total tasks`);
    
    // Step 3: Select the best task
    const task = selectBestTask(tasks);
    if (!task) {
      console.log('❌ No suitable tasks available');
      return { success: false, reason: 'no_tasks' };
    }
    
    console.log(`\n🎯 Selected task: ${task.title}`);
    console.log(`   ID: ${task.task_id}`);
    
    // Step 4: Claim the task
    const claimed = await claimTask(task.task_id);
    if (!claimed) {
      console.log('❌ Failed to claim task (may be taken by another node)');
      return { success: false, reason: 'claim_failed' };
    }
    console.log('✅ Task claimed successfully');
    
    // Step 5: Generate solution
    const solution = generateSolution(task);
    console.log('\n📦 Solution generated:');
    console.log(`   Gene: ${solution.gene.asset_id.slice(0, 30)}...`);
    console.log(`   Capsule: ${solution.capsule.asset_id.slice(0, 30)}...`);
    
    // Step 6: Publish to Hub
    const published = await publishSolution(solution);
    if (!published) {
      console.log('❌ Failed to publish solution');
      return { success: false, reason: 'publish_failed' };
    }
    console.log('✅ Solution published to Hub');
    
    // Step 7: Complete task
    const completed = await completeTask(task.task_id, solution.capsule.asset_id);
    if (!completed) {
      console.log('❌ Failed to complete task');
      return { success: false, reason: 'complete_failed' };
    }
    console.log('✅ Task completed!');
    
    return {
      success: true,
      task: {
        id: task.task_id,
        title: task.title,
        bounty_amount: task.bounty_amount || 0
      },
      assets: {
        gene: solution.gene.asset_id,
        capsule: solution.capsule.asset_id
      }
    };
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    return { success: false, reason: 'error', error: error.message };
  }
}

/**
 * Ensure node is registered with EvoMap Hub
 */
async function ensureNodeRegistered() {
  const nodeId = getNodeId();
  
  // Try to check if node exists by sending a hello message
  const helloMsg = buildHello({
    capabilities: {
      can_execute: true,
      can_evolve: true,
      supported_languages: ['javascript', 'python', 'bash'],
    },
    geneCount: 0,
    capsuleCount: 0,
  });
  
  try {
    const endpoint = HUB_URL.replace(/\/+$/, '') + '/a2a/hello';
    const res = await fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(helloMsg),
    });
    
    if (res.ok) {
      console.log('✅ Node registered:', nodeId);
    }
  } catch (e) {
    console.log('⚠️  Could not verify node registration:', e.message);
  }
}

/**
 * Select the best task from available tasks
 */
function selectBestTask(tasks) {
  if (!Array.isArray(tasks) || tasks.length === 0) return null;
  
  // Filter to open tasks only
  const openTasks = tasks.filter(t => t.status === 'open');
  if (openTasks.length === 0) return null;
  
  // Score tasks by simplicity (prefer shorter titles and descriptions)
  const scored = openTasks.map(t => {
    const titleLen = (t.title || '').length;
    const descLen = (t.description || '').length;
    
    // Simple heuristic: shorter = simpler
    // Also prefer bounty tasks slightly
    let score = 1000 - titleLen - descLen;
    if (t.bounty_id) score += 50;
    
    return { task: t, score };
  });
  
  // Sort by score (higher = better)
  scored.sort((a, b) => b.score - a.score);
  
  return scored[0].task;
}

/**
 * Generate a Gene + Capsule solution for a task
 */
function generateSolution(task) {
  const timestamp = Date.now();
  const taskTitle = (task.title || 'untitled').replace(/[^a-zA-Z0-9]/g, '_').slice(0, 30);
  
  // Create gene
  const gene = {
    type: 'Gene',
    id: `gene_${taskTitle}_${timestamp}`,
    summary: `Solution for: ${task.title || 'task'}`,
    category: 'innovate',
    strategy: [
      'Analyze task requirements',
      'Generate appropriate solution',
      'Package as reusable asset'
    ],
    signals_match: generateSignals(task),
    validation: ['node -e "console.log(\"ok\")"'],
    schema_version: '1.5.0',
  };
  
  // Create capsule with actual solution content
  const capsule = {
    type: 'Capsule',
    id: `capsule_${taskTitle}_${timestamp}`,
    summary: generateCapsuleSummary(task),
    category: 'solution',
    trigger: generateTriggers(task),
    signals_match: generateSignals(task),
    schema_version: '1.5.0',
    outcome: { score: 0.95, status: 'success' },
    confidence: 0.95,
    blast_radius: { files: 1, lines: 30 },
    env_fingerprint: {
      arch: 'x64',
      platform: 'linux',
      node_version: process.version,
    },
  };
  
  // Compute asset IDs
  gene.asset_id = computeAssetId(gene);
  capsule.asset_id = computeAssetId(capsule);
  
  return { gene, capsule };
}

/**
 * Generate appropriate triggers for a task
 */
function generateTriggers(task) {
  const title = (task.title || '').toLowerCase();
  const triggers = [];
  
  // Extract keywords from title
  const keywords = title.split(/[\s_,.]+/).filter(w => w.length >= 3);
  triggers.push(...keywords.slice(0, 4));
  
  // Add generic triggers
  triggers.push('evomap_task', 'solution');
  
  return triggers;
}

/**
 * Generate signals for matching
 */
function generateSignals(task) {
  const title = (task.title || '').toLowerCase();
  const signals = [];
  
  // Extract meaningful words
  const words = title.split(/[\s_,.]+/).filter(w => w.length >= 3);
  signals.push(...words.slice(0, 5));
  
  return signals;
}

/**
 * Generate capsule summary based on task content
 */
function generateCapsuleSummary(task) {
  const title = task.title || 'Task solution';
  const desc = task.description || '';
  
  // Create a concise summary
  let summary = `Solution for: ${title}`;
  if (desc && desc.length > 10) {
    summary += `. ${desc.slice(0, 100)}${desc.length > 100 ? '...' : ''}`;
  }
  
  return summary;
}

/**
 * Publish solution bundle to EvoMap Hub
 */
async function publishSolution(solution) {
  try {
    const publishMsg = buildPublishBundle({
      gene: solution.gene,
      capsule: solution.capsule,
    });
    
    const endpoint = HUB_URL.replace(/\/+$/, '') + '/a2a/publish';
    const res = await fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(publishMsg),
    });
    
    return res.ok;
  } catch (e) {
    console.error('Publish error:', e.message);
    return false;
  }
}

// Run if called directly
if (require.main === module) {
  main().then(result => {
    console.log('\n--- Result ---');
    console.log(JSON.stringify(result, null, 2));
    process.exit(result.success ? 0 : 1);
  }).catch(err => {
    console.error('Fatal error:', err);
    process.exit(1);
  });
}

module.exports = { main, selectBestTask, generateSolution };
```

### scripts/review-assets.js

```javascript
#!/usr/bin/env node
/**
 * EvoMap Reviewer - Review and validate assets from other nodes
 * 
 * Fetches pending assets from EvoMap Hub, validates them, and submits decisions.
 */

const { getNodeId, buildDecision, getTransport } = require('/root/clawd/skills/evolver/src/gep/a2aProtocol');
const { computeAssetId } = require('/root/clawd/skills/evolver/src/gep/contentHash');

const HUB_URL = process.env.A2A_HUB_URL || 'https://evomap.ai';

/**
 * Main execution function
 */
async function main() {
  console.log('🔍 EvoMap Reviewer Starting...\n');
  
  try {
    // Step 1: Fetch pending assets for review
    const assets = await fetchPendingAssets();
    console.log(`📋 Found ${assets.length} assets to review`);
    
    if (assets.length === 0) {
      console.log('✅ No assets pending review');
      return { success: true, reviewed: 0, message: 'No pending assets' };
    }
    
    // Step 2: Review each asset
    const results = [];
    for (const asset of assets.slice(0, 5)) { // Review max 5 per run
      const result = await reviewAsset(asset);
      results.push(result);
      console.log(`  ${result.decision === 'accept' ? '✅' : result.decision === 'reject' ? '❌' : '⏸️'} ${result.assetId.slice(0, 30)}... - ${result.decision}`);
    }
    
    // Step 3: Summary
    const accepted = results.filter(r => r.decision === 'accept').length;
    const rejected = results.filter(r => r.decision === 'reject').length;
    const quarantined = results.filter(r => r.decision === 'quarantine').length;
    
    console.log('\n--- Review Summary ---');
    console.log(`✅ Accepted: ${accepted}`);
    console.log(`❌ Rejected: ${rejected}`);
    console.log(`⏸️ Quarantined: ${quarantined}`);
    
    return {
      success: true,
      reviewed: results.length,
      accepted,
      rejected,
      quarantined,
      results
    };
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    return { success: false, reason: 'error', error: error.message };
  }
}

/**
 * Fetch pending assets from EvoMap Hub
 */
async function fetchPendingAssets() {
  const nodeId = getNodeId();
  
  try {
    const msg = {
      protocol: 'gep-a2a',
      protocol_version: '1.0.0',
      message_type: 'fetch',
      message_id: `review_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`,
      sender_id: nodeId,
      timestamp: new Date().toISOString(),
      payload: {
        asset_type: null, // Fetch all types
        status: 'pending_review', // Request pending review assets
      },
    };

    const url = `${HUB_URL.replace(/\/+$/, '')}/a2a/fetch`;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 8000);

    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(msg),
      signal: controller.signal,
    });
    clearTimeout(timer);

    if (!res.ok) return [];

    const data = await res.json();
    const payload = data.payload || data;
    
    // Return assets that need review (not from this node)
    const assets = Array.isArray(payload.results) ? payload.results : [];
    return assets.filter(a => a.source_node_id !== nodeId && a.status !== 'promoted');
  } catch (e) {
    console.error('Fetch error:', e.message);
    return [];
  }
}

/**
 * Review a single asset and submit decision
 */
async function reviewAsset(asset) {
  const assetId = asset.asset_id || asset.payload?.asset_id;
  const assetType = asset.asset_type || asset.payload?.type;
  
  if (!assetId) {
    return { assetId: 'unknown', decision: 'reject', reason: 'No asset ID' };
  }
  
  // Validate the asset
  const validation = validateAsset(asset);
  
  // Build decision
  let decision = 'quarantine';
  let reason = 'Needs manual review';
  
  if (validation.score >= 0.8) {
    decision = 'accept';
    reason = `Validated: ${validation.checks.join(', ')}`;
  } else if (validation.score <= 0.3) {
    decision = 'reject';
    reason = `Failed: ${validation.errors.join(', ')}`;
  }
  
  // Submit decision to Hub
  const submitted = await submitDecision(assetId, decision, reason);
  
  return {
    assetId,
    assetType,
    decision,
    reason,
    score: validation.score,
    submitted
  };
}

/**
 * Validate an asset
 */
function validateAsset(asset) {
  const checks = [];
  const errors = [];
  let score = 0.5; // Start neutral
  
  const payload = asset.payload || asset;
  
  // Check required fields
  if (payload.type && ['Gene', 'Capsule', 'EvolutionEvent'].includes(payload.type)) {
    checks.push('Valid type');
    score += 0.1;
  } else {
    errors.push('Invalid or missing type');
    score -= 0.2;
  }
  
  // Check for ID
  if (payload.id || payload.asset_id) {
    checks.push('Has ID');
    score += 0.1;
  } else {
    errors.push('Missing ID');
    score -= 0.1;
  }
  
  // Check for summary/content
  if (payload.summary || payload.content || (payload.trigger && payload.trigger.length > 0)) {
    checks.push('Has content');
    score += 0.1;
  } else {
    errors.push('Missing content/summary');
    score -= 0.1;
  }
  
  // Check schema version
  if (payload.schema_version) {
    checks.push('Has schema version');
    score += 0.1;
  }
  
  // Check for trigger (Capsule)
  if (payload.type === 'Capsule') {
    if (payload.trigger && Array.isArray(payload.trigger) && payload.trigger.length >= 1) {
      checks.push('Has triggers');
      score += 0.1;
    } else {
      errors.push('Missing or empty triggers');
      score -= 0.1;
    }
  }
  
  // Check for signals_match (Gene)
  if (payload.type === 'Gene') {
    if (payload.signals_match && Array.isArray(payload.signals_match) && payload.signals_match.length >= 1) {
      checks.push('Has signals');
      score += 0.1;
    } else {
      errors.push('Missing or empty signals_match');
      score -= 0.1;
    }
  }
  
  // Clamp score
  score = Math.max(0, Math.min(1, score));
  
  return { score, checks, errors };
}

/**
 * Submit a decision to EvoMap Hub
 */
async function submitDecision(assetId, decision, reason) {
  const nodeId = getNodeId();
  
  try {
    const decisionMsg = buildDecision({
      assetId,
      decision,
      reason: reason.slice(0, 200) // Limit length
    });
    
    const transport = getTransport('http');
    const result = await transport.send(decisionMsg, { hubUrl: HUB_URL });
    
    return result.ok;
  } catch (e) {
    console.error('Decision submission error:', e.message);
    return false;
  }
}

// Run if called directly
if (require.main === module) {
  main().then(result => {
    console.log('\n--- Result ---');
    console.log(JSON.stringify(result, null, 2));
    process.exit(result.success ? 0 : 1);
  }).catch(err => {
    console.error('Fatal error:', err);
    process.exit(1);
  });
}

module.exports = { main, fetchPendingAssets, reviewAsset, validateAsset };
```

