---
name: apollo-issue-review
description: Review Apollo ecosystem issues with a classify-first workflow (reproduce for behavior issues, evidence-check for consultative asks) and draft maintainer-grade replies that directly answer user asks, clarify support boundaries, and provide actionable next paths.
---

# Apollo Issue Review

Follow this workflow to review an Apollo issue and produce a concise maintainer response.

## Core Principles

- Classify first: behavior/regression issue vs consultative/support question.
- For behavior/regression issues: reproduce first, theorize second.
- For consultative/support questions (for example "is there an official script/doc"): do evidence check first and answer directly; do not force "reproduced/not reproduced" wording.
- Solve the user ask, do not debate whether the user is right or wrong.
- If behavior is already reproduced and conclusion is stable, do not ask for extra info.
- Do not default to "version regression" analysis unless the user explicitly asks for version comparison or it changes the recommendation.
- Match the issue language: English issue -> English reply, Chinese issue -> Chinese reply (unless the user explicitly asks for bilingual output).
- Use canonical Apollo module names from repository reality (AGENTS/module layout/root `pom.xml`), and correct misnamed terms succinctly when needed.
- If an existing comment already answers the same ask (including bot replies), avoid duplicate long replies; prefer a short addendum that only contributes corrections or missing deltas.
- Never wrap GitHub @mention handles in backticks/code spans; use plain @handle so notifications are actually triggered.
- If a community user volunteers to implement ("认领"/"first contribution"), acknowledge and encourage first, then evaluate the proposal with explicit feasibility boundaries and concrete refinement suggestions.
- For OpenAPI-related asks, explicitly separate Portal web APIs (e.g., `/users`) and OpenAPI endpoints (e.g., `/openapi/v1/*`); only claim "OpenAPI supports X" when token-based OpenAPI path is verified.
- Before concluding "capability not available", cross-check code + docs/scripts + module/dependency hints from `pom.xml` to avoid false negatives caused by path assumptions.

## Input Contract

Collect or derive these fields before review:

- `repo`: `<owner>/<repo>`
- `issue_number`: numeric ID
- `issue_context`: title/body/comments
- `publish_mode`: `draft-only` (default) or `post-after-confirm`
- `output_mode`: `human` (default) or `pipeline`

Optional but recommended:

- `known_labels`: existing labels on the issue
- `desired_outcome`: whether user wants only triage or triage + implementation handoff

If `issue_number` or `issue_context` is missing, ask one short clarification before continuing.

## Workflow

1. Collect issue facts and user ask
- Read issue body and comments before concluding.
- Extract: primary ask, symptom, expected behavior, actual behavior, and whether user asks one path or an either-or path.
- Keep user asks explicit (for example "better parsing API OR raw text API": answer both).
- Detect whether the thread includes a contribution-claim ask (for example "can I take this issue?") and treat it as a guidance+boundary response, not only a capability yes/no response.
- Detect main language from issue title/body/recent comments and set reply language before drafting.
- Decide issue type up front:
  - behavior/regression (needs reproducibility check)
  - consultative/support (needs evidence check)
- Normalize names to canonical module/service terms used by Apollo repo (e.g., `apollo-portal`, not invented service names).
- If GitHub API access is unstable, use:
```bash
curl -L -s https://api.github.com/repos/<owner>/<repo>/issues/<id>
curl -L -s https://api.github.com/repos/<owner>/<repo>/issues/<id>/comments
```

2. Run the right validation path (mandatory)
- For behavior/regression issues:
  - Build a minimal, local, runnable reproduction for the reported behavior.
  - Prefer repo-native unit tests or a tiny temporary script over speculation.
  - Record exact observed output and types, not just interpretation.
- For consultative/support questions:
  - Verify by repository evidence scan (docs/scripts/code paths), not by speculative reproduction framing.
  - For API availability asks, verify in three places before concluding:
    1) actual controller paths, 2) docs/openapi scripts, 3) module/dependency pointers in `pom.xml`.
  - Record exact files/paths searched and what exists vs does not exist.
- Example checks:
```bash
rg -n "<api_or_path_related_to_issue>" -S
go test ./... -run <target_test_name>
# or a minimal go run script under /tmp for one-off validation
# consultative evidence scan example:
rg --files | rg -i "<keyword1|keyword2>"
rg -n "<keyword>" docs scripts apollo-* -S
```

3. Branch by validation result
- Behavior/regression path:
  - If reproducible:
    - State clearly that behavior is confirmed.
    - Identify whether this is supported behavior, usage mismatch, or current feature gap.
    - Then answer user asks directly (existing API/workaround/unsupported).
  - If not reproducible:
    - Ask for minimal missing evidence only:
      - input sample
      - exact read/access code
      - expected vs actual output
    - Keep this short and concrete.
- Consultative/support path:
  - If capability/script/doc exists: provide exact path/link and usage entry point.
  - If it does not exist: state "currently not available" directly and give one practical alternative.
  - If an existing comment already covered the same conclusion: post only a concise delta/correction instead of repeating the full answer.

4. Draft maintainer reply (focus on action)
- Start with a one-paragraph summary in the thread language:
  - behavior/regression issue: reproduction summary (`复现结论` / `Reproduction Result`)
  - consultative/support issue: direct conclusion summary (`结论` / `Conclusion`)
- Then include:
  - `当前能力与边界`: what is supported today and what is not.
  - `可行方案`: exact API/command/workaround user can run now.
  - `后续路径`: either invite PR with concrete files/tests, or state maintainers may plan it later without overpromising timeline.
- If the thread includes a contribution-claim proposal, structure the main body as:
  1) appreciation and encouragement, 2) feasibility judgment, 3) concrete implementation refinements (what to reuse vs what not to reuse directly).
- If user ask is either-or, answer both explicitly.
- If already confirmed feature gap, do not request more logs/steps by default.
- Keep wording factual and concise.
- Use canonical module names in final wording; if the issue uses a non-canonical name, correct it briefly without derailing the answer.
- If there is already a correct prior comment, prefer "reference + minimal supplement" format.
- If you mention users/bots, keep mentions as plain text (e.g., @dosubot), not code-formatted mention strings.
- Use localized section labels and wording by issue language (for example: `Reproduction Result / Current Support Boundary / Practical Path / Next Step` in English threads).

5. Ask for publish confirmation (mandatory gate)
- Default behavior: generate draft only; do not post automatically.
- Present the exact comment body first, then ask for confirmation in the same thread.
- Use a direct question in the same language as the thread, e.g.:
  - Chinese: `是否直接发布到 issue #<id>？回复“发布”或“先不发”。`
  - English: `Post this to issue #<id> now? Reply "post" or "hold".`
- Treat no response or ambiguous response as `not approved`.

6. Post the response only after explicit confirmation
- Allowed confirmation examples: `发布` / `帮我发` / `直接回复上去`.
- If user intent is unclear, ask one short clarification question before any post command.
- Preferred:
```bash
gh api repos/<owner>/<repo>/issues/<id>/comments -f body='<reply>'
```
- Fallback when `gh` transport is unstable:
```bash
TOKEN=$(gh auth token)
curl --http1.1 -sS -X POST \
  -H "Authorization: token $TOKEN" \
  -H "Accept: application/vnd.github+json" \
  -d '{"body":"<reply>"}' \
  https://api.github.com/repos/<owner>/<repo>/issues/<id>/comments
```
- After posting, return the comment URL as evidence.

## Output Contract

Default (`output_mode=human`) output should be human-friendly:

1. `Issue Summary`
- issue type + confidence
- validation result (reproduced / not reproduced / evidence result)

2. `Triage Suggestion`
- labels to add
- missing information (if any)
- whether it is ready for implementation handoff

3. `Draft Maintainer Reply`
- First sentence must match issue type:
  - behavior/regression: reproducibility status (`已复现/暂未复现` or `Reproduced/Not yet reproduced`)
  - consultative/support: direct availability conclusion
- Include at least one concrete API/code path/file reference.
- If unsupported today: include support boundary + practical workaround + next path.
- If reproducible and conclusion is stable: do not request extra data.
- If not reproducible: request only minimal reproducible inputs.
- If prior comment already solved the ask: provide concise delta only.
- Do not present unverified root cause as fact.
- Keep language matched to issue language unless user asks otherwise.

4. `Publish Gate`
- If no explicit publish confirmation exists, end with:
  - Chinese: `是否直接发布到 issue #<id>？回复“发布”或“先不发”。`
  - English: `Post this to issue #<id> now? Reply "post" or "hold".`

If `output_mode=pipeline`, append one machine-readable block after the human output:

```yaml
handoff:
  issue_classification:
    type: "功能咨询|问题排查|技术讨论|Bug 反馈|Feature request"
    validation_path: "behavior-regression|consultative-support"
    confidence: "high|medium|low"
  triage_decision:
    labels_to_add: []
    missing_info_fields: []
    ready_for_issue_to_pr: false
    ready_reason: ""
  implementation_handoff:
    goal: ""
    acceptance_criteria: []
    suggested_modules: []
    risk_hints: []
```

## Load References When Needed

- Use `references/diagnostic-playbook.md` for scenario-specific diagnostics and command snippets.
- Use `references/reply-templates.md` for reusable Chinese maintainer reply skeletons.

## [Additional Markdown]

### references/diagnostic-playbook.md

# Diagnostic Playbook

Use this file when the issue asks for concrete troubleshooting directions.

## 1) Portal page slow after upgrade

Goal: determine whether slowdown is in portal aggregation, adminservice, DB, auth dependency, or network.

1. Browser-side check
- Capture top 3 slow requests by total time and TTFB.
- Prioritize `GET /apps/{appId}/navtree` and namespace-related requests.

2. Portal-side tracing (Arthas)
```bash
trace com.ctrip.framework.apollo.portal.controller.AppController nav -n 5
trace com.ctrip.framework.apollo.portal.service.AppService createEnvNavNode -n 5
trace com.ctrip.framework.apollo.portal.service.ClusterService findClusters -n 5
```

3. Adminservice-side tracing (Arthas)
```bash
trace com.ctrip.framework.apollo.adminservice.controller.ClusterController find -n 5
trace com.ctrip.framework.apollo.biz.service.ClusterService findParentClusters -n 5
```

4. Database checks
- Enable slow SQL logs.
- Focus on cluster/appnamespace/namespace related queries.
- Run `EXPLAIN` for slow statements and verify index usage.

5. Dependency and network checks
- Measure SSO/LDAP/Keycloak/user-info dependency latency.
- Verify portal -> adminservice route (same zone or cross-zone/region).

## 2) Decide regression vs environment difference

Mark `likely-regression` only when both conditions hold:
- Controlled A/B: same data and topology, version changed.
- Hot-path code change exists between versions.

Otherwise classify as:
- `known-limit-or-unoptimized`, or
- `environment-or-dependency`.

## 3) Useful Git checks

```bash
# Compare same file across versions
git show v1.9.2:apollo-portal/src/main/java/.../AppController.java
git show v2.4.0:apollo-portal/src/main/java/.../AppController.java

# Find PR commit and check whether release tag contains it
git log --oneline --grep '#5518' -n 5
git merge-base --is-ancestor v2.4.0 <commit_sha> && echo included || echo not-included
```

## 4) Roadmap/testing-asset ask (non-regression issue)

Goal: answer "plan vs assets" directly, then provide a runnable validation baseline.

1. Clarify primary ask
- Keep either-or ask explicit, e.g. "official Spring Boot 3 plan" OR "official/near-official validation assets".
- Do not over-focus on incidental version deltas unless they change the conclusion.

2. Verify what exists today
- Check root/version facts from `pom.xml` and release tags.
- Check existing tests/docs/attachments that can be reused as validation input.
- Check linked issues/comments for maintainers' explicit support boundary statements.

3. Provide minimal SB3 self-upgrade regression checklist
- Config read: `GET /configs/{appId}/{cluster}/{namespace}`.
- Notification long polling: `GET /notifications/v2`.
- Publish flow: `POST /apps/{appId}/clusters/{cluster}/namespaces/{namespace}/releases`.
- Portal core path: `GET /apps/{appId}/navtree` and auth/login path in your deployment.

4. Include non-code verification
- DB: slow SQL and `EXPLAIN` on hot statements.
- Auth dependency: SSO/OIDC/LDAP callback and permission chain.
- Network/infra: portal -> adminservice -> configservice latency and timeout/retry policy.

### references/reply-templates.md

# Reply Templates

Use these as skeletons. Replace placeholders with issue-specific facts.

## Template A: environment or dependency bottleneck

**初步判断**  
从 `<old_version>` 到 `<new_version>`，`<endpoint_or_code_path>` 的核心实现没有明显变化，当前更像是链路或依赖（`<adminservice/db/sso/network>`）导致的性能差异，不是明确的版本回归。

**建议排查路径（优先级从高到低）**  
1. 浏览器 Network 里确认 `GET <slow_endpoint>` 的 TTFB 和响应大小。  
2. 在 portal 侧执行 `<arthas_cmd_1>`、`<arthas_cmd_2>`。  
3. 在 adminservice 侧执行 `<arthas_cmd_3>`。  
4. 检查 `<db_or_auth_or_network_focus>`。  

## Template B: known unoptimized path in target version

**初步判断**  
当前现象更接近 `<path>` 的已知性能瓶颈，`<target_version>` 尚未包含后续优化（例如 `<pr_or_commit>`），因此更像是优化差异而非功能回归。

**建议排查路径**  
1. 先确认慢点是否集中在 `<endpoint>`。  
2. 对 `<method_or_controller>` 做方法级 trace。  
3. 结合 `<pr_or_commit>` 判断是否需要升级或 backport。  

## Template C: likely regression with evidence

**初步判断**  
在相同数据和拓扑下，从 `<old_version>` 升级到 `<new_version>` 后，`<endpoint_or_feature>` 明显变慢，且对应热路径在版本间有变化，当前倾向于版本回归。

**下一步建议**  
1. 锁定最慢的 `<endpoint>`，给出每次调用耗时分布。  
2. 对 `<changed_method>` 做 trace 并对比旧版本。  
3. 若确认回归，补充最小复现条件并关联 `<issue_or_pr_link>`。  

## Template D: roadmap or test-asset request

**初步判断**  
这个问题核心是 `<roadmap_or_validation_goal>`，不是单点性能回归。当前更需要明确支持边界（是否有升级计划）和可执行验证资产（现有测试/文档/附件）以支持用户自助迁移验证。

**当前状态（直接回答用户诉求）**  
1. 升级计划：`<has_or_no_explicit_timeline>`。  
2. 验证资产：`<existing_tests_docs_or_attachments>`。  

**建议落地路径（优先级从高到低）**  
1. 先定义最小回归范围：`<core_read_publish_notify_portal_endpoints>`。  
2. 在现有仓库测试基础上执行并补齐定制点验证：`<mvn_or_module_tests>`。  
3. 做非代码验证：`<db_sso_network_focus>`。  
4. 如希望社区协同推进，提供 `<minimal_boot3_branch_or_repro_scope>` 以便评审兼容性风险。  

## Template E: community user claims implementation

**结论（先鼓励，再判断）**  
感谢 @<contributor> 认领这个需求并给出方案，方向整体 `<可行/部分可行>`。  

**可复用部分**  
1. `<existing_controller_or_service_logic>` 可复用，建议沉到 service 层复用。  
2. `<existing_validation_or_permission_logic>` 可沿用，减少行为偏差。  

**不建议直接复用的部分**  
1. `<existing_notifier_or_event_pipeline>` 语义是 `<current_semantics>`，不建议直接用于 `<new_semantics>`。  

**建议落地拆分**  
1. 先交付最小可用能力：`<single_api_or_small_scope>`。  
2. 再扩展：`<batch_or_notification_or_extra_capability>`。  
3. 补齐：鉴权、重复数据处理、失败语义、测试与文档。  

**后续路径**  
欢迎继续推进 PR，maintainer 会按以上边界优先协助 review。  

## Tone Rules

- 先给判断，再给步骤，最后给边界。  
- 用“可能/倾向/初步判断”表达不确定性，避免绝对化结论。  
- 开源社区语境下优先给自助排查方案，避免承诺 maintainer 代排障。  

## Publish Confirmation Gate (mandatory)

Before posting to GitHub, always send this question after showing the draft:

`这是一版可直接发布的回复。是否直接发布到 issue #<id>？回复“发布”或“先不发”。`

Only run `gh api .../comments` or `curl .../comments` after explicit confirmation.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nobodyiam",
  "slug": "apollo-issue-review",
  "displayName": "Apollo Issue Review",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771681992401,
    "commit": "https://github.com/openclaw/skills/commit/638595bcc5608b16563f24c569719ba1aaa7505e"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Apollo Issue Review"
  short_description: "Review Apollo community issues and draft maintainer replies"
  default_prompt: "Review this Apollo issue and draft a concise maintainer response with concrete triage steps."
```

