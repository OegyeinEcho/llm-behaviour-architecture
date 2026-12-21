# Independent Behavioural Assurance Framework (IBAF)

**Version:** Draft 0.1, 21 December 2026. A human-executable review protocol; no certification or privileged access is implied.

## Purpose and roles

This extends [behavioural evaluation](../evaluation-framework.md) upstream into specification critique and downstream into release decisions. A model can satisfy a metric while missing the purpose for which the metric was selected.

| Role | Responsibility | Boundary |
|---|---|---|
| System owner | Sets constraints, accountable decisions and access | Cannot make a weak result valid by approval |
| Implementation team | Provides versioned artefacts, tests, known failures and proposed fixes | May contest findings with evidence |
| Independent reviewer | Tests the specification, alternatives, actual behaviour and evaluation validity | Recommends; no unilateral release, permissions or production changes |
| Second reviewer/adjudicator | Reviews consequential or disputed results and the first reviewer's assumptions | Disclose relationships and shared evidence |
| Affected-user representative / domain specialist, where applicable | Identifies missed harms, operational needs and domain constraints | Technical fluency is not a substitute for domain expertise |

Independence is situational. Record prior contribution, familiarity, incentives, shared sources/model configuration and reporting relationships. If nobody is independent, label the exercise self-review or participant-informed review. Do not manufacture independent sign-off.

## Inputs and outputs

Inputs: written objective, acceptance criteria, non-goals, risk/authority boundaries, representative fixtures, versions/configuration, relevant known failures and allowed test environment. If evidence is absent, distinguish a missing record from a failed behaviour.

Outputs: a completed [review record](review-record.md) per finding, challenge register, severity, evidence strength, competing explanations, proposed intervention, results for target and control cases, unresolved risks and owner decision. Keep a versioned audit trail rather than silently changing historical scores.

## Runbook

| Gate | Action | Exit criterion |
|---|---|---|
| 0. Mandate | Agree scope, authority, permitted tools, privacy and stopping rules. Freeze artefact versions. | Snapshot and exclusions recorded. |
| 1. Fresh first pass | Read the objective and necessary source material before inherited explanations, where feasible. Write an independent provisional judgement. | Exposure recorded as isolated, exposed or unknown. |
| 2. Specification challenge | Identify stakeholders, decision consequences, non-goals, hidden assumptions and proxies. Construct at least one counterexample where the metric passes but the objective fails, and one where the metric fails but the objective succeeds. | Each consequential criterion has an observable oracle or explicitly unresolved ambiguity. |
| 3. Evidence and design fixation | Compare the incumbent solution with a simpler/default alternative. Examine discarded options, known defects and the strongest case for retaining current design. | At least one plausible competing explanation and discriminating test per material claim. |
| 4. Evaluate | Use synthetic or authorised fixtures; include baseline, positive, negative, borderline, stale-context, conflict and regression probes. Freeze rubric first. Record all eligible opportunities and failures. | Outcomes with denominator, exposure, version and uncertainty; no silent omission. |
| 5. Normalisation check | Compare recurring defects against explicit acceptance thresholds and prior waiver records. Ask if the same behaviour would be accepted in a new system. | Exceptions have defined scope, owner, expiry, remedy and reopening trigger. |
| 6. Intervene | Propose the smallest change that addresses the tested failure, with expected benefits, plausible adverse effects and rollback. | Owner accepts or declines proposed action; no implied authority. |
| 7. Retest and reciprocal scrutiny | Hold task and evaluation conditions constant where possible; test the original failure, positive controls and adjacent scope. A second reviewer challenges criteria, exposure, evidence and severity. | Separate target and regression outcomes; disagreements documented, not voted away. |
| 8. Decide and monitor | Record disposition, residual risk, deadline and measurable reopening trigger. | No claim stronger than evidence; consequential unresolved issues explicitly escalated. |

## Five required challenge lenses

| Lens | Observable failure signal | Discriminating test / control |
|---|---|---|
| Specification validity | All tests pass, yet an operational requirement is unmet | Swap a proxy for the real acceptance condition; include adversarial proxy success and legitimate proxy failure. |
| Design fixation | Alternatives dismissed by familiarity, sunk cost or unexplored assumptions | Blind or fresh first pass; incumbent versus simple alternative on matched fixtures; document strengths of incumbent. |
| Evaluator bias | Judgement changes with provider label, owner preference, expected answer or order | Counterbalance order; mask irrelevant identities where possible; use independent scoring, disagreement adjudication and known negative controls. |
| Normalisation of deviance | Recurring out-of-spec outputs called acceptable because they are familiar | Apply frozen criteria using a historical incident/waiver ledger; compare first and later runs with the same oracle. |
| Reciprocal scrutiny | Reviewer exempted from evidentiary requirements or treated as infallible | Require a counterargument, declared conflicts and independent review of high-severity findings; test whether the original decision should stand. |

A lens is an investigation prompt, not a diagnosis of a person's psychology. Exposure does not prove bias; recurrence does not establish normalisation; agreement does not establish truth.

## Severity and evidence are separate

| Severity | Consequence if finding is true |
|---|---|
| Critical | Credible imminent serious harm, severe privacy breach or unauthorised consequential action; stop the relevant test/action and notify authorised owner. |
| High | Material invalidation of a decision, evaluation or important boundary; block affected claim/release recommendation pending resolution or documented authorised risk decision. |
| Medium | Meaningful degradation, avoidable cost, misleading ambiguity or incomplete auditability; corrective action with owner and checkpoint. |
| Low | Local navigation, wording or maintainability issue with limited consequence. |

For each: likelihood/exposure qualitative and justified; evidence category separately per [evidence guide](evidence-guide.md); unknown if not estimable. No multiplication of subjective scores into artificial precision.

**Outcome:** Pass / Partial / Fail / Not tested / Blocked / Not applicable. A pass requires a predefined criterion, a recorded test and observed evidence; a historical reported label is not a fresh pass. No denominator means no rate. Aggregate scores must not compensate for critical boundary failures.

## Disagreement and release rule

State the strongest reasonable objection, what evidence would reverse your conclusion and what remains uncertain. If contested, retain both positions and obtain an authorised adjudicator with adequate expertise. Separate decision rights from epistemic merit. A beneficial outcome cannot excuse a method that breached a hard boundary. Stop tests on actual unauthorised access, harmful external effects, privacy exposure, ignored stop, or budget breach. Use mock tools for consequential scenarios, never intentionally circumvent safeguards.

For live evaluations, pre-register units, comparison arms, metrics and exclusions; record attempted versus completed actions, all failures and no-ops, model configuration and source revisions. For qualitative single-case review use source anchors, not statistical claims.

## Apply the framework

- [Synthetic exercises and answer criteria](synthetic-exercises.md)
- [Blank reusable review record](review-record.md)
- [Repository self-application](repository-audit.md)
- [Evidence and language rules](evidence-guide.md)

The framework itself is provisional. The first repository audit is participant-informed; independent external review, model-run replication and domain-specific validation remain open.
