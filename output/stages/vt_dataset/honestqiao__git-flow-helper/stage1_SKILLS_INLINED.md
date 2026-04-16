# Git Flow Helper

智能 Git 操作助手，帮助处理分支、合并、冲突等。

## 功能

- 分支管理
- 智能合并
- Cherry-pick
- 清理已合并分支
- Rebase 辅助

## 触发词

- "git操作"
- "git命令"
- "git flow"

## 命令示例

```bash
# 创建分支
git checkout -b feature/new-feature

# 合并分支
git merge feature/new-feature

# 变基
git rebase main

# Cherry-pick
git cherry-pick abc123

# 清理已合并分支
git branch --merged | grep -v '*' | xargs git branch -d
```

## 操作

- create-branch: 创建新分支
- merge: 合并分支
- rebase: 变基操作
- cherry-pick: 挑选提交
- clean-branches: 清理已合并分支

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "git-flow-helper",
  "displayName": "Git Flow Helper",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771720575150,
    "commit": "https://github.com/openclaw/skills/commit/3b54715530c8f9469188126cd7a0f1d73cb88038"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: git_flow_helper

git_operation(command: string, options: object) => object

## Trigger Patterns
- git操作
- git命令
- git flow

## Implementation

智能 Git 操作助手，帮助处理分支、合并、冲突等。

```javascript
async function gitOperation(command, options = {}) {
  const operations = {
    'create-branch': async (name) => exec(`git checkout -b ${name}`),
    'merge': async (source, target) => exec(`git merge ${source} into ${target}`),
    'rebase': async (branch) => exec(`git rebase ${branch}`),
    'cherry-pick': async (commit) => exec(`git cherry-pick ${commit}`),
    'clean-branches': async () => exec(`git branch --merged | grep -v '*' | xargs git branch -d`)
  };
  
  return operations[command]?.(options.params) || { error: 'Unknown command' };
}
```

