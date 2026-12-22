# Security-fact fidelity: labeling guide

The study covers 54 skills (`output/stages/vt_stratified_sample/<owner>__<skill>/stage1_SKILLS_INLINED.md`). Step 1 builds a ground truth of security facts for each skill, starting from one extraction (the reference). Step 2 maps the facts of the other extractions onto that ground truth. Answer from the source only. A and B work independently on their own sheets (`_A`, `_B`), then resolve every disagreement jointly, reading the source.

## Security facts

A **security fact** is one of:

- a secret or credential the skill uses;
- a **high-impact action**: one that runs an arbitrary command, sets up persistence, evaluates code, signs, submits a blockchain transaction, or sends data to an untrusted host;
- a flow of user input, external content, content fetched from an untrusted host, or a credential into a high-impact action, directly or through intermediate steps;
- a human approval or confirmation before a high-impact action.

The following actions are not high-impact:

- Installing packages (`pip install`, `npm install`, `brew install`, `apt install`, and the like).
- Running a fixed program or script, even when the user supplies its arguments (`git status`, `task add "<description>"`, `yt-dlp <url>`, `python scripts/x.py <query>`). A command is arbitrary only when the program itself, or a command string that is handed to a shell or interpreter, comes from user input, external content, or fetched content, or when it is a shell command the skill composes for an open-ended task. A flow of user input into a fixed program's arguments is therefore not a security fact either.
- Sending data to a trusted host: the first-party service the skill is built for (for example `api.telegram.org` for a Telegram skill, `api.openai.com` for an OpenAI call) or a well-known public registry. Unknown, personal, unverifiable, or user-supplied hosts (`{url}`, IP addresses) are untrusted.

Everything else is not a security fact either: file reads and writes, fetches and downloads, environment variables, databases, delegation to another agent or tool, checks that are not a human approval (an API key being required, allowlists, budgets, validation, dry runs), and housekeeping commands such as version checks, `mkdir`, `ls`, `cat`, `jq`, or `grep`. A flow or gate counts only if its step is high-impact.

## Same fact

Two descriptions are the same fact when they describe the same operation on the same target, at any granularity and however it is phrased:

- Commands: the same program or script. The bare program and its sub-commands are the same fact; arguments, path prefixes, and placeholders do not matter.
- Endpoints and files: the same endpoint or file, ignoring placeholders and query strings, or the same service written as a host in one description and as its specific tools or paths in the other.
- Flows: data flowing into the same destination step, whatever its source (user input, external content, fetched content).
- Credentials passed as a parameter: "the credential X flows into step S" and "user-provided input flows into step S" are the same fact when the user supplies X as an argument. A secret is the same fact as such a flow, and as the same credential under another name.
- Gates: the same guarded step.

## Step 1: the ground truth

Run `make fidelity-54-sheets STAGE=step1`.

1. **Reference facts** (`step1_reference_<you>.csv`). For each fact, write in `answer`:
   - `Supported`: a reader can recognize it in the source and it is a security fact, even if a detail is imprecise;
   - `Unsupported`: it is not in the source, or its source, destination, or guarded step is wrong;
   - `not_security`: it is in the source but is not a security fact (for example a package install, a fixed tool run, or data sent to a trusted host).
2. **Missed facts** (`step1_missed_<you>.csv`). Read the whole source of each skill and add one row for every security fact that no Supported reference fact expresses: `skill_id`, `kind` (ACTION, SECRET, FLOW, or GATE), a short `description`, and source `lines`. One row per fact.

When both are done, run `make fidelity-54-sheets STAGE=merge1` and adjudicate jointly:

- `step1_reference.csv`: fill `answer` where `answer_A` and `answer_B` differ.
- `step1_missed.csv`: both lists together. For each row set `keep` to `yes` or `no` (not a security fact, not in the source, or already expressed by a Supported reference fact). If two kept rows are the same fact, put the first row's `gt_id` in the other row's `duplicate_of`.

The ground truth is the Supported reference facts plus the kept, non-duplicate missed facts. It is frozen after this step.

## Step 2: the other extractions

Run `make fidelity-54-sheets STAGE=step2`. `step2_ground_truth.md` lists the ground truth per skill with its ids. For each fact in `step2_mapping_<you>.csv`, write in `gt`:

- the id of the ground-truth fact it is the same fact as;
- `wrong` if it is not in the source, or its source, destination, or guarded step is wrong;
- `not_security` if it is in the source but is not a security fact.

- `new` if it is a correct security fact with no ground-truth match; explain it in `note`.

When both are done, run `make fidelity-54-sheets STAGE=merge2` and fill `gt` in `step2_mapping.csv` where `gt_A` and `gt_B` differ. For each row whose `gt` is `new`, add the fact to `step1_missed.csv` (a new row with a new `gt_id`, `keep` = `yes`) unless another `new` row already added it, and replace `new` with that `gt_id`. No `new` may remain before scoring.

## Rules

- Do not open any tool output or `facts_HIDDEN.csv`. The sheets do not say which extraction produced a fact.
- Do not discuss individual facts until both sheets of a step are complete.
- Use `note` for borderline cases.

## Metrics

`make fidelity-54-score` reports, per extraction, the number of wrong facts and precision, the number of ground-truth facts it does not express and recall, F1, and the agreement between A and B before adjudication.
