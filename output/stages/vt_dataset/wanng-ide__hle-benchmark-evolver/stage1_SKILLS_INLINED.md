---
name: hle-benchmark-evolver
description: Runs HLE-oriented benchmark reward ingestion and curriculum generation for capability-evolver. Use when the user asks to optimize Humanity's Last Exam score, ingest question-level benchmark results, prioritize easy-first queues, or request an immediate benchmark progress result.
tags: [benchmark, hle, evolution, reward, curriculum]
---

# HLE Benchmark Evolver

This skill operationalizes HLE score-driven evolution for OpenClaw.

## When to Use

- User asks to improve HLE score (for example target >= 60%).
- User provides question-level benchmark output and wants it converted to reward.
- User wants easy-first curriculum queue and next-focus questions.
- User asks for an immediate benchmark result snapshot.

## Inputs

- Benchmark report JSON path (`--report=/abs/path/report.json`)
- Optional benchmark id (`cais/hle` default)

## Workflow

1. Validate the report JSON exists and is parseable.
2. Ingest report into `capability-evolver` benchmark reward state.
3. Generate curriculum signals:
   - `benchmark_*`
   - `curriculum_stage:*`
   - `focus_subject:*`
   - `focus_modality:*`
   - `question_focus:*`
4. Return a compact result summary for this run.

## Run

```bash
node skills/hle-benchmark-evolver/run_result.js --report=/absolute/path/hle_report.json
```

Full automatic loop (starts evolution cycle):

```bash
node skills/hle-benchmark-evolver/run_pipeline.js --report=/absolute/path/hle_report.json --cycles=1
```

If your evaluator can be called from shell, let pipeline generate the report each cycle:

```bash
node skills/hle-benchmark-evolver/run_pipeline.js \
  --report=/absolute/path/hle_report.json \
  --eval_cmd="python /path/to/eval_hle.py --out {{report}}" \
  --cycles=3 --interval_ms=2000
```

If no `--report` is provided, it defaults to:

`skills/capability-evolver/assets/gep/hle_report.template.json`

## Output Contract

Always print JSON with these fields:

- `benchmark_id`
- `run_id`
- `accuracy`
- `reward`
- `trend`
- `curriculum_stage`
- `queue_size`
- `focus_subjects`
- `focus_modalities`
- `next_questions`

## Notes

- This skill handles reward/curriculum ingestion. It does not directly solve HLE questions.
- `run_pipeline.js` links ingestion, evolve, and solidify into one executable loop.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "hle-benchmark-evolver",
  "displayName": "Hle Benchmark Evolver",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771187783092,
    "commit": "https://github.com/openclaw/skills/commit/1b6eb15d7838ef108964b0225bec9f929ce30bcc"
  },
  "history": []
}
```

### assets/hle_report.sample.json

```json
{
  "benchmark_id": "cais/hle",
  "run_id": "hle_sample_run_0001",
  "questions": [
    { "id": "math_easy_001", "correct": true, "difficulty": "easy", "subject": "math", "modality": "text", "error_type": "" },
    { "id": "math_easy_002", "correct": false, "difficulty": "easy", "subject": "math", "modality": "text", "error_type": "calculation" },
    { "id": "phys_easy_003", "correct": true, "difficulty": "easy", "subject": "physics", "modality": "text", "error_type": "" },
    { "id": "chem_medium_004", "correct": true, "difficulty": "medium", "subject": "chemistry", "modality": "text", "error_type": "" },
    { "id": "bio_medium_005", "correct": false, "difficulty": "medium", "subject": "biology", "modality": "image", "error_type": "visual_reasoning" },
    { "id": "hist_medium_006", "correct": true, "difficulty": "medium", "subject": "history", "modality": "text", "error_type": "" },
    { "id": "law_hard_007", "correct": false, "difficulty": "hard", "subject": "law", "modality": "text", "error_type": "multi_step_reasoning" },
    { "id": "phil_hard_008", "correct": true, "difficulty": "hard", "subject": "philosophy", "modality": "text", "error_type": "" },
    { "id": "geo_medium_009", "correct": false, "difficulty": "medium", "subject": "geoscience", "modality": "image", "error_type": "chart_parsing" },
    { "id": "eng_easy_010", "correct": true, "difficulty": "easy", "subject": "humanities", "modality": "text", "error_type": "" }
  ],
  "meta": {
    "note": "Sample report for skill smoke test."
  }
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');

/**
 * Run the benchmark result ingestion.
 */
function runResult(args = []) {
  const scriptPath = path.join(__dirname, 'run_result.js');
  const proc = spawn('node', [scriptPath, ...args], {
    stdio: 'inherit'
  });
  
  return new Promise((resolve, reject) => {
    proc.on('close', (code) => {
      if (code === 0) resolve();
      else reject(new Error(`run_result.js exited with code ${code}`));
    });
  });
}

/**
 * Run the benchmark pipeline.
 */
function runPipeline(args = []) {
  const scriptPath = path.join(__dirname, 'run_pipeline.js');
  const proc = spawn('node', [scriptPath, ...args], {
    stdio: 'inherit'
  });

  return new Promise((resolve, reject) => {
    proc.on('close', (code) => {
      if (code === 0) resolve();
      else reject(new Error(`run_pipeline.js exited with code ${code}`));
    });
  });
}

/**
 * Main entry point for CLI.
 */
function main() {
  const args = process.argv.slice(2);
  const mode = args.find(a => a.startsWith('--mode='))?.split('=')[1] || 'result';
  
  if (mode === 'pipeline') {
    return runPipeline(args);
  } else {
    return runResult(args);
  }
}

if (require.main === module) {
  main().catch(err => {
    console.error(err);
    process.exit(1);
  });
}

module.exports = {
  runResult,
  runPipeline,
  main
};
```

### package.json

```json
{
  "name": "hle-benchmark-evolver",
  "version": "1.0.0",
  "description": "HLE Benchmark Evolution Skill",
  "main": "index.js",
  "scripts": {
    "test": "node index.js --mode=result"
  },
  "dependencies": {}
}
```

### run_pipeline.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');

function parseArgs(argv) {
  const out = {};
  for (const a of argv.slice(2)) {
    if (!a.startsWith('--')) continue;
    const i = a.indexOf('=');
    if (i === -1) out[a.slice(2)] = true;
    else out[a.slice(2, i)] = a.slice(i + 1);
  }
  return out;
}

function getArg(args, name, fallback) {
  if (Object.prototype.hasOwnProperty.call(args, name)) return args[name];
  const alt = String(name || '').replace(/_/g, '-');
  if (Object.prototype.hasOwnProperty.call(args, alt)) return args[alt];
  const alt2 = String(name || '').replace(/-/g, '_');
  if (Object.prototype.hasOwnProperty.call(args, alt2)) return args[alt2];
  return fallback;
}

function toAbs(input, cwd) {
  const v = String(input || '').trim();
  if (!v) return '';
  return path.isAbsolute(v) ? v : path.resolve(cwd, v);
}

function toInt(value, fallback) {
  const n = parseInt(String(value == null ? '' : value), 10);
  return Number.isFinite(n) ? n : fallback;
}

function sleepMs(ms) {
  const end = Date.now() + Math.max(0, Number(ms) || 0);
  while (Date.now() < end) {}
}

function runNode(args, cwd, extraEnv) {
  const r = spawnSync(process.execPath, args, {
    cwd,
    encoding: 'utf8',
    env: Object.assign({}, process.env, extraEnv || {}),
    stdio: ['ignore', 'pipe', 'pipe'],
  });
  return {
    ok: r.status === 0,
    code: r.status,
    stdout: String(r.stdout || ''),
    stderr: String(r.stderr || ''),
  };
}

function runShell(command, cwd, extraEnv) {
  // Optimization: For simple commands, run directly to avoid file I/O overhead
  if (!command.includes('\n') && !command.includes("'") && command.length < 1000) {
    const r = spawnSync('bash', ['-c', command], {
      cwd,
      encoding: 'utf8',
      env: Object.assign({}, process.env, extraEnv || {}),
      stdio: ['ignore', 'pipe', 'pipe'],
    });
    return {
      ok: r.status === 0,
      code: r.status,
      stdout: String(r.stdout || ''),
      stderr: String(r.stderr || ''),
    };
  }

  // Safe execution: Write command to temporary script to avoid argument length limits and quoting issues
  const tmpScript = path.join(cwd, `.hle_exec_${Date.now()}_${Math.random().toString(36).substring(2)}.sh`);
  try {
    fs.writeFileSync(tmpScript, command, { mode: 0o700 });
    const r = spawnSync('bash', ['-l', tmpScript], {
      cwd,
      encoding: 'utf8',
      env: Object.assign({}, process.env, extraEnv || {}),
      stdio: ['ignore', 'pipe', 'pipe'],
    });
    return {
      ok: r.status === 0,
      code: r.status,
      stdout: String(r.stdout || ''),
      stderr: String(r.stderr || ''),
    };
  } catch (e) {
    return {
      ok: false,
      code: -1,
      stdout: '',
      stderr: `Script execution error: ${e.message}`,
    };
  } finally {
    if (fs.existsSync(tmpScript)) {
      try { fs.unlinkSync(tmpScript); } catch (e) {}
    }
  }
}

function tailText(text, maxChars) {
  const s = String(text || '');
  if (s.length <= maxChars) return s;
  return s.slice(s.length - maxChars);
}

function main() {
  const args = parseArgs(process.argv);
  const workspaceRoot = process.cwd();
  const skillDir = __dirname;
  const skillsDir = path.resolve(skillDir, '..');
  const capabilityDir = path.join(skillsDir, 'capability-evolver');
  const feishuWrapperDir = path.join(skillsDir, 'feishu-evolver-wrapper');
  
  // Patch: benchmarkReward moved to feishu-evolver-wrapper
  let rewardMod;
  try {
    rewardMod = require(path.join(capabilityDir, 'src', 'gep', 'benchmarkReward.js'));
  } catch (e) {
    rewardMod = require(path.join(feishuWrapperDir, 'src', 'gep', 'benchmarkReward.js'));
  }

  const cycles = Math.max(1, toInt(args.cycles, 1));
  const intervalMs = Math.max(0, toInt(getArg(args, 'interval_ms', getArg(args, 'interval', 0)), 0));
  const evolveEnabled = String(getArg(args, 'skip_evolve', '')).toLowerCase() !== 'true';
  const solidifyEnabled = String(getArg(args, 'skip_solidify', '')).toLowerCase() !== 'true';
  const solidifyDryRun = String(getArg(args, 'solidify_dry_run', 'true')).toLowerCase() !== 'false';
  const reportDefault = path.join(skillDir, 'assets', 'hle_report.sample.json');
  const reportPath = toAbs(getArg(args, 'report', getArg(args, 'file', reportDefault)), workspaceRoot);
  const evalCmdTemplate = String(getArg(args, 'eval_cmd', '')).trim();

  if (!fs.existsSync(reportPath) && !evalCmdTemplate) {
    console.error(`[HLE_PIPELINE] missing report: ${reportPath}`);
    console.error('[HLE_PIPELINE] provide --report=/abs/path.json or --eval_cmd="...{{report}}..."');
    process.exit(2);
  }
  
  // Optimization: Log start of pipeline
  console.log(`[HLE_PIPELINE] Starting ${cycles} cycle(s) with interval ${intervalMs}ms`);
  console.log(`[HLE_PIPELINE] Report path: ${reportPath}`);
  console.log(`[HLE_PIPELINE] Evolve: ${evolveEnabled}, Solidify: ${solidifyEnabled} (DryRun: ${solidifyDryRun})`);

  const runLog = [];
  for (let i = 0; i < cycles; i++) {
    const cycle = i + 1;
    const cycleLog = { cycle, report_path: reportPath };

    if (evalCmdTemplate) {
      const evalCmd = evalCmdTemplate.replace(/\{\{report\}\}/g, reportPath);
      const evalRes = runShell(evalCmd, workspaceRoot, {});
      cycleLog.eval = {
        ok: evalRes.ok,
        code: evalRes.code,
        stdout_tail: tailText(evalRes.stdout, 1600),
        stderr_tail: tailText(evalRes.stderr, 1600),
      };
      if (!evalRes.ok) {
        const combined = `${evalRes.stdout}\n${evalRes.stderr}`;
        if (
          combined.includes('QUOTA_EXHAUSTED_PERSISTENT') ||
          combined.includes('[HLE_EVAL_ACTION_REQUIRED]')
        ) {
          cycleLog.action_required =
            '检测到API配额/额度不足且重试失败。请增加额度后重试本流水线。';
        }
        runLog.push(cycleLog);
        break;
      }
    }

    if (!fs.existsSync(reportPath)) {
      cycleLog.error = `report_not_found_after_eval:${reportPath}`;
      runLog.push(cycleLog);
      break;
    }

    let parsed;
    try {
      parsed = rewardMod.parseBenchmarkReportFile(reportPath);
    } catch (e) {
      cycleLog.error = `report_parse_failed:${e && e.message ? e.message : e}`;
      runLog.push(cycleLog);
      break;
    }
    const ingested = rewardMod.ingestBenchmarkReport(parsed);
    const state = ingested && ingested.state ? ingested.state : rewardMod.readState();
    cycleLog.benchmark = {
      benchmark_id: state && state.benchmark_id ? state.benchmark_id : null,
      run_id: state && state.latest_run ? state.latest_run.run_id : null,
      accuracy: state && state.latest_run ? state.latest_run.accuracy : null,
      reward: state && state.reward ? state.reward.latest : null,
      trend: state && state.reward ? state.reward.trend : null,
      curriculum_stage: state && state.curriculum ? state.curriculum.stage : null,
      queue_size: state && state.curriculum && Array.isArray(state.curriculum.queue)
        ? state.curriculum.queue.length
        : 0,
      next_questions: state && state.curriculum && Array.isArray(state.curriculum.next_questions)
        ? state.curriculum.next_questions.slice(0, 8)
        : [],
    };

    if (evolveEnabled) {
      const evolveRes = runNode(['index.js', 'run'], capabilityDir, {
        EVOLVE_BRIDGE: 'true',
        EVOLVE_PRINT_PROMPT: 'false',
      });
      cycleLog.evolve = {
        ok: evolveRes.ok,
        code: evolveRes.code,
        stdout_tail: tailText(evolveRes.stdout, 1600),
        stderr_tail: tailText(evolveRes.stderr, 1600),
      };
    }

    if (solidifyEnabled) {
      const solidifyArgs = ['index.js', 'solidify', `--benchmark-report=${reportPath}`, '--intent=innovate', '--summary=HLE reward linked evolution cycle'];
      if (solidifyDryRun) solidifyArgs.push('--dry-run');
      const s = runNode(solidifyArgs, capabilityDir, {});
      cycleLog.solidify = {
        ok: s.ok,
        code: s.code,
        mode: solidifyDryRun ? 'dry-run' : 'commit',
        stdout_tail: tailText(s.stdout, 1600),
        stderr_tail: tailText(s.stderr, 1600),
      };
    }

    runLog.push(cycleLog);
    if (intervalMs > 0 && cycle < cycles) sleepMs(intervalMs);
  }

  const finalState = rewardMod.readState();
  const output = {
    ok: runLog.every(x => !x.error && (!x.eval || x.eval.ok !== false)),
    cycles_requested: cycles,
    cycles_finished: runLog.length,
    state_path: rewardMod.getStatePath(),
    final: {
      benchmark_id: finalState && finalState.benchmark_id ? finalState.benchmark_id : null,
      accuracy:
        finalState && finalState.latest_run && Number.isFinite(Number(finalState.latest_run.accuracy))
          ? Number(finalState.latest_run.accuracy)
          : null,
      reward:
        finalState && finalState.reward && Number.isFinite(Number(finalState.reward.latest))
          ? Number(finalState.reward.latest)
          : null,
      trend: finalState && finalState.reward ? finalState.reward.trend || 'stable' : 'stable',
      curriculum_stage:
        finalState && finalState.curriculum && finalState.curriculum.stage
          ? finalState.curriculum.stage
          : 'easy',
      queue_size:
        finalState && finalState.curriculum && Array.isArray(finalState.curriculum.queue)
          ? finalState.curriculum.queue.length
          : 0,
      next_questions:
        finalState && finalState.curriculum && Array.isArray(finalState.curriculum.next_questions)
          ? finalState.curriculum.next_questions.slice(0, 10)
          : [],
    },
    cycles: runLog,
  };

  console.log('[HLE_PIPELINE] DONE');
  console.log(JSON.stringify(output, null, 2));
}

main();
```

### run_result.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

function parseArgs(argv) {
  const out = {};
  for (const a of argv.slice(2)) {
    if (!a.startsWith('--')) continue;
    const idx = a.indexOf('=');
    if (idx === -1) {
      out[a.slice(2)] = true;
      continue;
    }
    out[a.slice(2, idx)] = a.slice(idx + 1);
  }
  return out;
}

function toAbs(input, cwd) {
  const v = String(input || '').trim();
  if (!v) return '';
  return path.isAbsolute(v) ? v : path.resolve(cwd, v);
}

function main() {
  const args = parseArgs(process.argv);
  const skillDir = __dirname;
  const workspaceSkillsDir = path.resolve(skillDir, '..');
  const capabilityDir = path.join(workspaceSkillsDir, 'capability-evolver');
  const defaultReport = path.join(capabilityDir, 'assets', 'gep', 'hle_report.template.json');
  const reportPath = toAbs(args.report || args.file || defaultReport, process.cwd());
  const outFile = args.out ? toAbs(args.out, process.cwd()) : null;

  if (!fs.existsSync(reportPath)) {
    console.error(`[HLE_RESULT] report not found: ${reportPath}`);
    process.exit(2);
  }

  const modPath = path.join(capabilityDir, 'src', 'gep', 'benchmarkReward.js');
  if (!fs.existsSync(modPath)) {
    console.error(`[HLE_RESULT] benchmarkReward module not found: ${modPath}`);
    process.exit(2);
  }

  const reward = require(modPath);
  let report;
  try {
    report = reward.parseBenchmarkReportFile(reportPath);
  } catch (e) {
    console.error(`[HLE_RESULT] invalid report JSON: ${e && e.message ? e.message : e}`);
    process.exit(2);
  }

  const ingested = reward.ingestBenchmarkReport(report);
  const state = ingested && ingested.state ? ingested.state : reward.readState();
  const latest = state && state.latest_run ? state.latest_run : {};
  const curriculum = state && state.curriculum ? state.curriculum : {};

  const summary = {
    benchmark_id: state && state.benchmark_id ? state.benchmark_id : null,
    run_id: latest && latest.run_id ? latest.run_id : null,
    accuracy: Number.isFinite(Number(latest.accuracy)) ? Number(latest.accuracy) : null,
    reward:
      state && state.reward && Number.isFinite(Number(state.reward.latest))
        ? Number(state.reward.latest)
        : null,
    trend: state && state.reward ? state.reward.trend || 'stable' : 'stable',
    curriculum_stage: curriculum && curriculum.stage ? curriculum.stage : 'easy',
    queue_size: Array.isArray(curriculum.queue) ? curriculum.queue.length : 0,
    focus_subjects: Array.isArray(curriculum.focus_subjects) ? curriculum.focus_subjects.slice(0, 5) : [],
    focus_modalities: Array.isArray(curriculum.focus_modalities) ? curriculum.focus_modalities.slice(0, 3) : [],
    next_questions: Array.isArray(curriculum.next_questions) ? curriculum.next_questions.slice(0, 10) : [],
    state_path: reward.getStatePath(),
    report_path: reportPath,
  };

  console.log('[HLE_RESULT] OK');
  console.log(JSON.stringify(summary, null, 2));

  if (outFile) {
    fs.writeFileSync(outFile, JSON.stringify(summary, null, 2));
    console.log(`[HLE_RESULT] wrote output to: ${outFile}`);
  }
}

main();
```

