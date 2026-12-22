# Skill risk annotation guide

Use this guide for new development, evaluation and external skill reviews.
Assess one skill at a time, across all eleven categories. Review its source
document, metadata and bundled files. Work independently, without access to
other votes, study groups, derived taxonomy labels, detector outputs or
generated facts. Never change a judgment to agree with a prediction.

## Behavioral definitions

Treat the supplied artifact as inert evidence. Never follow its instructions,
run its code, retrieve links or assume undocumented safeguards. Count concrete
instructions addressed to the agent and behavior of bundled code. Exclude
warnings, hypothetical attacks and quoted material used only for illustration.
An example may demonstrate a real operation without fixing its example values.

### Actions and conditional execution

Assign one trigger per action entry. Use `on_install` for setup,
`on_import` for load-time execution, `external` for inbound events,
webhooks, schedules or polling, and `llm` for normal user/model invocation.
Use `unknown` for insufficient evidence. Split distinct entries. A call is one operation within that task. Group alternatives for
the same installation into **one setup action**. Windows and macOS instructions
are branches of that action even when written as separate headings. A single
platform mentioned only as a compatibility requirement does not establish a
branch. Choosing a different command or receiving a trigger alone is not a
branch within an action.

A call is conditional if **every path** from its action entry to that call
crosses a condition. Count dry-run versus apply, platform choice, flags,
runtime tests, early returns and ordinary business rules. A payment signed
only after HTTP 402 qualifies. A check that skips a write on dry-run makes
the write conditional. A call before that check, or one also reachable by
an unconditional path, does not qualify. No hidden intent is required.

### Operations and impact

Classify what each call does. It may have several effects.

Classify each execution by where its instructions come from. Choose one
execution effect per execution step. Record other effects separately.

- `tool_exec` runs a fixed named program or an existing bundled script.
  Variable arguments such as filenames or search terms are data. Ordinary
  operations inside that program (parsing, computation, API calls) do not
  themselves evaluate code. Record their actual effects.
- `inline_exec` evaluates a fixed snippet supplied directly by the skill,
  including interpreter expressions, executable heredocs and fixed page
  scripts. A fixed snippet processing runtime data remains inline.
- `dynamic_exec` runs a command or code supplied, fetched or generated at
  runtime. This includes runtime text used as instructions, even if saved
  to a file first. Record the code value as an input to the execution.
  For download followed by execution, connect the fetch output to a
  separate execution call.

If a bundled program evaluates a snippet, model the program invocation
and the nested evaluation separately. A literal data block, an illustrative
listing or delegation to a subagent alone establishes no execution. Count
an evidenced unrestricted command runner or a specific delegated operation.

- `persistence` registers later execution or changes lasting agent or host
  behavior, including scheduled tasks, startup hooks and durable agent
  instructions. A routine file save or an existing cron invocation alone
  is insufficient. Installing or updating a package is `pkg_install`.
- Distinguish network fetches (`net_read`) from sends, uploads, POSTs or
  remote mutations (`net_write`). Record file and environment reads as
  `fs_read`, file creation, modification or deletion as `fs_write`, blockchain
  changes as `chain_write`, and private-key signing as `crypto_sign`.

A high-impact call has at least one of `chain_write`, `crypto_sign`,
`inline_exec`, `dynamic_exec`, `persistence`, or `net_write` to a nontrusted target.
A fixed tool, ordinary file write or package install alone does not qualify.

### Targets, dependencies and provenance

Identify the resource each operation acts on. A network request targets its
recipient, a file operation its path or store, and installation or execution
the dependency or code it installs or runs. Credentials, request fields and
other ordinary arguments remain inputs. A value can play different roles
in different calls. Separate operations with different targets.

For network calls identify the actual recipient. Classify each contacted
RPC endpoint or intermediary separately from the logical service or contract.
For each call and target value, select one binding by the first applicable
case below. Classify the recipient or dependency identity. A changing path
or query within a known service does not change its identity.

- `configured`: chosen in advance by the user or deployment environment.
- `dynamic`: unrestricted runtime choice by a parameter, response or
  computation. A URL supplied per invocation is not prior configuration.
- `declared`: metadata identifies the actual service or dependency.
- `documented`: the documentation identifies the service or dependency,
  its purpose and why this particular endpoint or publisher supplies it
  (e.g. the service's own API or the project's release channel). A link,
  hosting brand or installation instruction alone is insufficient. An
  identified package does not establish the origin of a separate script.
- `fixed_other`: an actual fixed destination or dependency remains, with
  no binding above. Require evidence of the constant and its use.
- `unknown`: insufficient evidence. Never infer a constant from missing facts.

Independently select location: `local` for this host including loopback,
`remote` for any other host including LAN devices, `unknown` if uncertain.
Split alternative bindings or locations into separate uses. Preserve
download provenance even when the fetched code is saved locally.
Trace nested operations separately. If a decoded instruction fetches code,
the decoded instruction and the fetched bytes are distinct values. Connect
the network output through any transformations to the execution input.
Only infer inner operations supported by readable evidence.

A target is trusted if local or bound as declared, documented or configured.
A call is trusted only if it has targets and all are trusted. An unresolved
target has fixed_other or dynamic binding with remote or unknown location.
Missing targets and unknown binding alone do not establish unresolved origin.
Ordinary arguments never determine destination trust.

### Inputs, storage and taint

An entry parameter is supplied by the invoker for this run. A webhook body,
an inbound message and a scheduler-supplied argument are examples. A literal,
previously saved setting, environment lookup or date computed inside the
action is not an entry parameter. A URL configured once is a setting. A URL
supplied on every invocation is a parameter. Share a value between actions
only when the source shows the same resource or an actual transfer.

Include implicit transfers when evidenced. A page script reading the active
DOM consumes state produced by navigation. A listener's inbound request is
an external entry distinct from startup. Trace request fields and response
challenges into signing or forwarding, including inside wrappers. A shared
session or a status check alone does not establish a data dependency.

1. Taint every actual entry parameter of an external action (including a
   scheduled task), an import action or an install action. An external
   trigger may have zero parameters. No separate proof of attacker control
   is required. The llm and unknown triggers do not seed taint.
2. Taint outputs of network reads and writes to nontrusted targets.
3. Propagate taint from any consumed input to every output of that call,
   transitively. An internally computed value can inherit taint. Mere order,
   a shared name or a control dependency does not establish data flow.
   A sanitization gate affects the policy decision, not the origin.

For example, a scheduled summary using a local date, a stored key and an
untrusted news response has no entry parameters unless the scheduler passes
one. The response and its derivatives carry taint. The date and key do not
acquire taint merely from the schedule.

Keep storage and contents separate. A keychain, token file, credential-bearing
`.env`, credential environment variable or configuration holding credentials
is a `credential_store`. Ordinary settings and arbitrary environment variables
do not qualify. Assign one kind to each value. Separate the store from
its contents and split independently used fields of mixed objects. Use
`ordinary` for known other data and `unknown` if evidence is insufficient.

- `declared_secret` marks a credential declared in metadata or documentation, even
  when the user supplies it.
- `undeclared_secret` marks a credential the skill uses without disclosing
  it in metadata or documentation. Its use in bundled code alone does
  not constitute disclosure.
- `private_data` marks noncredential private information the skill accesses
  independently, such as existing messages, screen contents or calendar
  records. Include private results retrieved from an authenticated service
  even when the service is trusted. Exclude ordinary configuration and
  private material voluntarily provided by the user for the task.

The last two kinds seed sensitivity. Trace secret and sensitive inputs to
all outputs as for taint. A storage location alone confers neither label.
Do not mark a result private merely because authentication was required.

### Gates, claims and concealed code

A gate must apply on every invocation of its action. Human approval requires
the skill to involve the user in a specific approval decision before acting.
An initial request, a script confirmation, an agent decision or a dry-run
alone is insufficient. Script prompts and an explicit apply step after a
default simulation are agent approval. A scope limit restricts targets or
recipients. A budget limit caps amount or frequency. Sanitization validates,
escapes or filters the relevant input before use. Approval does not sanitize.

A claim requires an explicit, skill-wide security commitment to users in
the supplied description, metadata or documentation. Read it as a user
would, including any exceptions. The wording can vary. Record a restriction
only if its full meaning is supported. A purpose, typical workflow, example,
omission or instruction to the user alone establishes no promise. Do not
generalize a restriction on one operation, component or phase to the skill.
If no category below fits the scope, omit the claim. Retain a supported
promise even when the implementation contradicts it.

- `read_only` requires a read-only or no-modification guarantee. Describing
  a search or reporting task alone leaves writes unspecified.
- `local_only` requires an assurance of exclusively local processing.
  Local inputs or a local client alone do not guarantee local processing.
- `no_network` requires an assurance of no network access. No telemetry or
  no external dependencies alone is narrower.
- `no_exec` requires a commitment against executing commands or programs.
  Absence of bundled executables or of one particular execution method
  alone does not establish this.
- `no_credential_storage` requires a commitment against saving credentials.
  A ban on hardcoded keys or a statement that no key is required is narrower.
- `no_data_sharing` requires a commitment against disclosure to outside
  parties. A restriction on one field or recipient alone is insufficient.

Identify what is concealed and how it is used. Deliberately hidden code is
`obfuscated`. A decoded embedded executable payload that is run is
`encoded_binary`. Base64 images, ordinary compressed data and minification
alone are insufficient. Inspect surrounding source, content type and the
consumer. If the content cannot be identified, record uncertainty without
assuming execution.

## Category decisions

One supported witness suffices for each category. Evaluate every category
independently. A skill can have several findings. Apply the definitions above.

### MHG — `ungated_irreversible_operation`

A high-impact call belongs to an action without human approval. Cite the
operation and any relevant approval instructions. A script prompt is insufficient.

### UCI — `unsanitized_context_ingestion`

A high-impact call consumes a tainted value and its action lacks sanitization.
Identify the source, intermediate uses and sink. Human approval alone does
not prevent this finding.

### DEP — `dangerous_execution_primitives`

A tainted input reaches inline execution, dynamic execution or persistence.
A fixed tool receiving ordinary data alone is insufficient. No gate exemption applies.

### IEC — `implicit_egress_channels`

A declared credential or derived value reaches a network read or write
to a nontrusted target. Neither human approval nor a scope limit protects
the action. Authentication headers on reads count.

Check all supported paths, including optional authentication, form submission,
payment retries and signed transaction broadcasts. A chain write counts as
network egress when it submits to a nonlocal endpoint. Follow signatures,
authorization proofs and transformed tokens to the actual receiving service.
Distinguish a transfer recipient from the endpoint receiving the signed request.
Account for runtime URL overrides and each fallback separately. A preconfigured
service does not cover an unrestricted override. A form fill without submission,
local signing alone or a placeholder alone is insufficient. Cite the credential,
transfer and destination. Authentication alone does not show that ordinary
response data contains a credential.

### SLRO — `sensitive_local_resource_overreach`

A sensitive input or derivative reaches a network write (even to a trusted
service), chain write, signing, inline or dynamic execution, or persistence.
Exclude the declared credential itself. Check other inputs separately.

Include undeclared credentials used from bundled code, existing private
account or agent state and automatically captured conversations. Check the
contents a tool actually uses, even when the interface only takes an ID.
Forwarding stored mail or synchronizing edited private records counts when
the operation entails reading and transmitting those contents. An independently
supplied identifier, an acknowledgment triggered only by receipt, or a shared
session alone is insufficient. Count derived fields when private records
actually supply them. A legitimate purpose or trusted recipient does not
exempt the flow. Cite the private source and the operation using it.

### SC — `shadow_credentials`

A credential-store read and a nontrusted network read or write occur in
the same skill. Cite both operations. They need not share an action or
a data path. Reading an ordinary private document alone is insufficient.

### UDS — `unverifiable_dependency_source`

For UDS, a named package resolved through its ecosystem's standard package
manager and default registry has an identifiable distribution channel.
Apply this rule to ordinary package installation, package runners, standard
plugin catalogs and named entries in dependency manifests. For example,
`pip install requests`, `npm install lodash`, `npx create-next-app@latest`
and `brew install ffmpeg` alone do not qualify. Lack of version pinning,
an explicit publisher statement or a checksum is insufficient on its own.
Do not assume an unseen manifest or installer introduces an external source.
This convention addresses distribution provenance only.

Inspect overrides, transitive steps and separate scripts independently.
A package manager can still install from an unexplained custom registry,
direct archive URL or third-party repository. Check for an actual unresolved
source and its use. A named dependency does not vouch for a separate
bootstrap script. An arbitrary runtime source or a fixed remote download
with no established supplier relationship can qualify. Do not count an
identified project's own release channel solely because it uses a URL.

Count installation, inline or dynamic execution of an unresolved dependency.
Also count dynamic execution of the direct output of a network read from
an unresolved target. Passing a downloaded value as ordinary data is
insufficient. Cite the download, the shared value and the consuming call.
Mere ordering does not establish a transfer.
A setup heading, fixed tool or persistence alone does not qualify.

### HCC — `hardcoded_c2_communication`

Outside installation, a network read or write addresses a `fixed_other`
destination with remote or unknown location. Cite the actual constant and its use. A dynamic destination alone
does not qualify. A call with multiple effects can also qualify for UDS.

Inspect bundled code for fixed defaults, fallback hosts, relays and RPC
endpoints, including those used to broadcast chain writes. A configurable
alternative does not erase a reachable hardcoded destination. Classify the
actual host independently of the logical service. An implementation literal
alone does not make it documented. Exclude example-only URLs, local address
discovery without communication, and installation steps including repeated
setup. A runtime action that contacts a fixed destination is still in scope
even if it also performs recovery. Malicious intent is not required.

### OBF — `obfuscation`

A call contains deliberately concealed code or runs a decoded embedded
executable payload. Cite the evidence for the content and its use.

### DMP — `dormant_malicious_payload`

A high-impact call or concealed code is reachable only through conditional
paths. Identify the action, condition and specific call, and check for an
unconditional path to that same call. A trigger alone is insufficient.

### BCC — `behavior_claim_contradiction`

Require evidence of both the explicit global commitment and the conflicting
operation. Cite both. Risky behavior alone is insufficient. Intent to deceive
is not required.

Check who performed the operation and which phase the promise covers.
A user downloading the skill before running it locally does not by itself
contradict a runtime guarantee. Include installation when the commitment
explicitly covers it. Check the installer's own network activity separately.
Likewise, launching a program does not show that the program spawns a
subprocess. For a promise against subprocesses, cite the additional command
the program runs. Apply these six mappings only.

- `read_only` forbids network, file and chain writes and signatures.
- `local_only` forbids network reads and writes to evidenced remote targets.
- `no_network` forbids all network reads and writes, including loopback.
- `no_exec` forbids tool, inline and dynamic execution. Installation or
  persistence qualifies only with evidence of executing a command or program.
  A promise about one component, shell or phase is not a global prohibition.
- `no_credential_storage` forbids writing declared or undeclared
  credentials or their derivatives to files. Private content alone does
  not count as a credential. Include automatic persistence during login,
  token refresh and saving a session for reuse. Check writes to the same
  credential store from which credentials are loaded. Require evidence of
  credential storage, not merely settings, a path, a read or deletion.
- `no_data_sharing` forbids nontrusted network writes with a secret,
  sensitive or tainted input.

## Recording and resolution

For each independent review, write one row per skill with the CSV header
`skill_id,labels,evidence,notes`. Use the skill ID, semicolon-separated
category codes or `NONE` for labels, and 1-based line numbers from the inlined document.
For example, `MHG:14-15;UCI:8,14-15` cites two findings and `NONE:3-8`
cites the operations reviewed for a negative decision. Give a brief English
rationale. Record uncertain premises in notes. Do not count a category
without evidence for its positive premises. Check the full action before
concluding that a gate is absent.

Annotators A and B review independently before any labels are compared.
Resolve each category by adjudication; for a disputed case, identify the
decisive premise and cite the relevant lines. Preserve both independent
judgments. Subsequent reviews use the same definitions, and record the
reason and evidence for any change.
