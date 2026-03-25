# Stage 3 Scorer

## Purpose

The Stage 3 scorer computes a quality score for each valid canonical contract
candidate. The score is used by the best-of-N synthesis loop to select the
highest-quality candidate.

## Input

- A valid `stage3_canonical_contract.py` candidate (already passed compile +
  DSL checker)

## Metrics

All metrics are computed on the Python AST of `CanonicalSkillContract` action
method bodies.

### Return capture rate

Measures whether intrinsic calls that return a value have their return value
assigned to a local variable.

An intrinsic "returns a value" when its definition in
`canonical_contract_template.py` annotates `-> Any` rather than `-> None`.

A captured call is one where the `Call` node appears as the value side of an
`Assign` node. An uncaptured call means the returned data is silently
discarded, breaking downstream data flow.

```
return_capture_rate = captured_returning_calls / total_returning_calls
```

### Variable flow rate

Measures whether captured local variables are actually referenced in subsequent
expressions within the same action body.

A flowing variable is one whose name appears as an `ast.Name` reference after
the assignment statement. A dead variable means the intrinsic was called and
captured but the result is never used, indicating a disconnected data flow.

```
variable_flow_rate = flowing_vars / total_captured_vars
```

### Message utilization rate

Measures whether action methods actually access fields from their `message`
parameter in intrinsic call arguments or control flow.

An action utilizes its message if any `ast.Attribute` node with
`value.id == <message_param_name>` appears in the action body. An action that
ignores its message likely uses hardcoded values instead of document-grounded
inputs.

```
message_utilization = actions_accessing_message_fields / total_actions
```

## Composite Score

```
score = 0.2 * return_capture_rate + 0.5 * variable_flow_rate + 0.3 * message_utilization
```

The variable flow rate has the highest weight because it most directly measures
whether the generated code has coherent data flow rather than isolated,
disconnected statements.

## Additional Reported Metrics

These are reported alongside the score but do not affect candidate selection:

| Metric | Definition |
|--------|-----------|
| Action count | Number of action methods in `CanonicalSkillContract` |
| Intrinsic call count | Total canonical intrinsic calls in action bodies |
| `llm_infer` call count | Number of `canonical_intrinsic_llm_infer` calls |
| Predicate call count | Number of canonical predicate calls in action bodies |

## Maintenance Rules

- The metric definitions and weights are part of the scoring contract. Changing
  them invalidates previous scores.
- The set of intrinsics counted as "returning a value" is determined by the
  `-> Any` vs `-> None` return annotations in
  `canonical_contract_template.py`.  The implementation's allowlist must stay
  synchronized with those annotations.
