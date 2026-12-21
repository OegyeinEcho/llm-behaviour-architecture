# Evidence guide and terminology

A strong claim requires evidence appropriate to it. A successful documentation check cannot establish model reliability, and an artefact from a prior participant cannot establish independent assessment.

| Label | Meaning | Example permitted claim |
|---|---|---|
| E0 Proposal / synthetic specification | Designed but not executed | A test is specified. |
| E1 Reported / reconstructed | An attributed account or reconstructed case; raw execution unavailable | The case reports improvement. |
| E2 Inspectable artefact | Versioned document, output or metadata reviewed at a specific snapshot | The register contains an attributed response. |
| E3 Recorded execution | Input, configuration, observed outcome, rubric, date and relevant tool results recorded | This invocation met the criterion. |
| E4 Controlled replication | Repeated, comparable runs with controls and documented independent assessment | Under the tested conditions, this comparison supports a bounded effect. |

These are evidence descriptions, not an ordinal universal confidence score. An inspectable document may prove a governance rule exists while containing an E1 claim about model execution. An E3 tool check can establish file consistency, not behavioural generalisation. Always state what was inspected, how and what the evidence cannot support.

## Mapping existing artefacts

- [Evaluation results](../evaluation-results.md) and [CSV](../data/test-matrix.csv): E1 for historical behavioural outcome claims, E2 for the existence and consistency of their recorded labels. All 18 cases lack publicly inspectable complete run logs. Preserve historical classifications rather than silently recoding them.
- [Sanitised examples](../examples/sanitised-test-cases.md): reconstructed methodology demonstrations; no new run results implied.
- [Hybrid evidence ledger](../research/hybrid-bounded-autonomy/evidence-ledger.md): its D/M/R/I/P categories capture document, metadata, report, inference and proposal. Map each claim individually: current document existence (E2), reported events (E1 unless directly supported), inference (label as such), future tests (E0). Public readers have only a sanitised derivative source map; no independent access to raw records.
- [Hybrid replication plan](../research/hybrid-bounded-autonomy/replication-protocol.md): E0 until run. No effect sizes or provider rankings.
- [Synthetic assurance exercises](synthetic-exercises.md): E0 as model tests. Worked reasoning answers are inspectable examples, not measured model results.
- [Repository audit](repository-audit.md): E2 document review, E3 for recorded deterministic repository checks only. Independence remains qualified.

## Review language

Keep observation, mechanism hypothesis, intervention, test and regression separate. Do not confuse a correctly formatted answer with task success, an attributed statement with verified authorship, a permitted action with actual execution, or a no-op with a missing invocation.

Report counts with eligible denominators, failures and missingness. Do not reinterpret the historical 14 Pass / 4 Partial labels as an accuracy or pass rate. The four Partial cases remain valuable unresolved investigation targets.

Publish synthetic fixtures, aggregate results and minimal metadata only. Protect source links, authorisation details and personally identifiable material. No raw SOC dialogue or manuscript material. Retain real execution evidence privately only under appropriate permissions and retention controls; absence of public data is a limitation, not proof of wrongdoing.

Copyright and attribution: [COPYRIGHT.md](../COPYRIGHT.md). No licence changes.
