---
name: git-auto
description: Git workspace automation (status/commit/push/log/diff)
version: 1.0.0
author: 무펭이 🐧
---

# git-auto

**Git Workspace Automation** — Streamline daily Git operations with intelligent defaults. Status checks, smart commits, safe pushes, and diff analysis in one skill.

## When to Use

- Check workspace status across multiple repos
- Generate meaningful commit messages from staged changes
- Push with safety checks (branch protection, conflict detection)
- View formatted logs and diffs
- Batch operations across monorepo subdirectories

## Commands

### status
```bash
# Show concise workspace status
git-auto status
# Multi-repo status scan
git-auto status --all
```
Returns: modified files, untracked files, branch info, ahead/behind count.

### commit
```bash
# Auto-generate commit message from diff
git-auto commit
# With explicit message
git-auto commit -m "feat: add user auth"
# Commit specific files
git-auto commit -f "src/auth.ts,src/types.ts"
```
Behavior:
1. Runs `git diff --staged` to analyze changes
2. Generates conventional commit message (feat/fix/refactor/docs/chore)
3. Validates message format before committing
4. Shows commit hash and summary

### push
```bash
# Push current branch with safety checks
git-auto push
# Force push (with confirmation)
git-auto push --force
```
Safety checks:
- Warns if pushing to main/master directly
- Checks for upstream conflicts
- Verifies remote exists

### log
```bash
# Last 10 commits, formatted
git-auto log
# Last N commits
git-auto log -n 20
# Filter by author
git-auto log --author "name"
```

### diff
```bash
# Staged changes
git-auto diff
# Working directory changes
git-auto diff --unstaged
# Between branches
git-auto diff main..feature-branch
```

## Smart Commit Message Format

Uses [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:` — New feature
- `fix:` — Bug fix
- `refactor:` — Code restructuring
- `docs:` — Documentation only
- `chore:` — Maintenance tasks
- `test:` — Adding/updating tests

## Integration

Works with any Git repository. No configuration needed — auto-detects `.git` directory and current branch. Pairs well with `code-review` skill for pre-commit analysis.

## Error Handling

| Situation | Behavior |
|-----------|----------|
| Not a git repo | Clear error message with suggestion |
| Merge conflicts | Shows conflict files, suggests resolution |
| No staged changes | Prompts to stage or shows unstaged changes |
| Auth failure | Suggests credential refresh |
| Detached HEAD | Warns and suggests creating branch |

## [Additional Markdown]

### GUIDE.md

# git-auto - Git 워크스페이스 자동화 🐧

워크스페이스의 git 작업을 자동화하는 스킬.

## 기능

### 1. status - 상태 확인
```bash
git status --short
```
- 변경된 파일 수와 종류 요약
- Modified, Added, Deleted 파일 분류
- 간결한 한글 요약 제공

### 2. commit - 자동 커밋
변경사항을 분석하여 의미있는 커밋 메시지를 자동 생성 후 커밋:
```bash
git add -A
git commit -m "자동생성된 메시지"
```

**커밋 메시지 생성 규칙:**
- 변경된 파일들을 분석하여 주요 변경사항 파악
- 파일 종류별 이모지 prefix 자동 선택:
  - `✨` feat: 새 기능, 스킬 추가 (skills/)
  - `🐛` fix: 버그 수정
  - `📝` docs: 문서 변경 (README, *.md)
  - `🔧` chore: 설정, 도구 변경
  - `🗃️` memory: 메모리 파일 업데이트 (memory/)
- 제목: 50자 이내, 한국어 OK
- 필요시 body에 상세 내역 추가

### 3. push - 푸시
현재 브랜치를 origin으로 푸시:
```bash
git push origin $(git branch --show-current)
```
- 기본적으로 `main` 브랜치 가정
- 실제 브랜치명 자동 감지

### 4. log - 커밋 로그
최근 N개 커밋 요약:
```bash
git log -n N --oneline --decorate
```
- 기본값: 최근 10개
- 커밋 해시, 메시지, 브랜치 정보 표시

### 5. diff - 변경사항 요약
마지막 커밋 이후 변경사항 요약:
```bash
git diff --stat
git diff --shortstat
```
- 파일별 변경 라인 수
- 전체 통계 (파일 수, 추가/삭제 라인)

## 안전 규칙

### 🚫 금지 사항
1. **Force push 절대 금지**
   - `git push --force` 또는 `-f` 옵션 사용 불가
   
2. **민감한 파일 커밋 방지**
   - `.secrets/` 디렉토리
   - `.env` 파일
   - 커밋 전 `.gitignore` 확인

3. **대규모 변경 시 확인**
   - 100개 이상 파일 변경 시 형님에게 확인 요청
   - `git diff --stat | wc -l` 로 체크

### ✅ 안전 가이드
- 커밋 전 항상 `git status` 먼저 확인
- 민감한 정보가 포함된 파일이 staged 되었는지 체크
- push 전 로컬 변경사항과 리모트 동기화 확인

## 사용 예시

**상태 확인:**
- "git 상태 보여줘"
- "변경사항 있어?"
- "git status"

**자동 커밋:**
- "커밋해줘"
- "변경사항 커밋"
- "자동 커밋"

**푸시:**
- "푸시해줘"
- "git push"
- "리모트에 올려줘"

**로그 확인:**
- "최근 커밋 보여줘"
- "git log"
- "커밋 히스토리"

**변경 요약:**
- "뭐 바뀌었어?"
- "diff 보여줘"
- "변경사항 요약"

---
> 🐧 Built by **무펭이** — [무펭이즘(Mupengism)](https://github.com/mupeng) 생태계 스킬


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mupengi-bot",
  "slug": "git-auto",
  "displayName": "Git Auto",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771382990533,
    "commit": "https://github.com/openclaw/skills/commit/a4217606ab9735f0a80f7edade9ad9ad7d765e72"
  },
  "history": []
}
```

### run.sh

```shell
#!/bin/bash
# git-auto/run.sh
# Git 워크스페이스 자동 관리

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
cd "$WORKSPACE"

ACTION="${1:-status}"

case "$ACTION" in
  status)
    echo "📊 Git 상태"
    git status --short
    echo ""
    MODIFIED=$(git status --short | grep -c "^ M" || true)
    ADDED=$(git status --short | grep -c "^??" || true)
    DELETED=$(git status --short | grep -c "^ D" || true)
    echo "변경: $MODIFIED개 | 추가: $ADDED개 | 삭제: $DELETED개"
    ;;

  commit)
    # 변경사항 확인
    if [ -z "$(git status --porcelain)" ]; then
      echo "❌ 커밋할 변경사항이 없습니다."
      exit 0
    fi

    # 자동 커밋 메시지 생성
    FILES=$(git status --porcelain)
    
    # 파일 종류별 분류
    if echo "$FILES" | grep -q "skills/"; then
      PREFIX="✨ feat:"
      MSG="스킬 업데이트"
    elif echo "$FILES" | grep -q "memory/"; then
      PREFIX="🗃️ memory:"
      MSG="메모리 파일 업데이트"
    elif echo "$FILES" | grep -q "\.md$"; then
      PREFIX="📝 docs:"
      MSG="문서 업데이트"
    else
      PREFIX="🔧 chore:"
      MSG="작업 파일 업데이트"
    fi

    COMMIT_MSG="$PREFIX $MSG"
    
    git add -A
    git commit -m "$COMMIT_MSG"
    echo "✅ 커밋 완료: $COMMIT_MSG"
    ;;

  push)
    BRANCH=$(git branch --show-current)
    git push origin "$BRANCH"
    echo "✅ 푸시 완료: origin/$BRANCH"
    ;;

  log)
    COUNT="${2:-10}"
    git log -n "$COUNT" --oneline --decorate
    ;;

  diff)
    echo "📊 변경사항 요약"
    git diff --stat
    echo ""
    git diff --shortstat
    ;;

  *)
    echo "❌ 알 수 없는 액션: $ACTION"
    echo "사용법: run.sh [status|commit|push|log|diff]"
    exit 1
    ;;
esac
```

