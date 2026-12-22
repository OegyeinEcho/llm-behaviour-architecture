# Repository assurance audit

**Date:** 21 December 2026. **Scope:** main and Hybrid research branch, including shared history, current content, navigation and quality of public evidence. This is a participant-informed documentary audit, not an external independent audit or an AI system safety assessment.

## Mandate and baseline

- main: `d5609a42e4428bfd7f38280be110ca38f51b41c6` (22 commits returned).
- research/hybrid-bounded-autonomy: `50fc480559da75575973f31263381236d38907e8` (25 commits returned; three additions beyond main).
- All 17 unique current file blobs were retrieved and matched to tree hashes. The 14 common file blobs are identical across the two branches; the research branch adds three files. Original release history and copyright are in scope for preservation.
- Commit metadata documents the evolution from core conceptual files, to diagrams and qualitative matrix, to limitations, citation/versioning and the separate December case. Commit messages are not proof of empirical work. Historical deleted blobs were not audited exhaustively; no new private data was retrieved.
- Reviewer: an AI assistant that contributed to the preceding Hybrid research and earlier repository drafting. Exposure is high; no independent second reviewer or user study was available. The review applies an independent assurance method, not independent sign-off.

## Gate 1–2: objective and acceptance challenge

The repository objective is a credible professional portfolio demonstrating behavioural reasoning and evaluation design. Its original README foregrounds context engineering, architecture and failure classification. A technically minded reader benefits from that material, but a hiring reader needs a short statement of the engineering problem, what the owner contributes, and which artefacts prove or illustrate each claim.

**Proxy failure:** more files, technical vocabulary or reported Pass labels can increase surface credibility without improving evidential strength. **Inverse:** a concise portfolio admitting unresolved cases may appear less polished while providing more trustworthy evidence. Success requires clear contribution, traceable claim strength, actionable methods and preserved historical records, not volume.

A competing framing is to keep a specialist context-engineering-only portfolio; its benefit is sharper scope and less speculative governance material. The Hybrid case and assurance process justify a broader framing, provided the reader can separate conceptual architecture, historical qualitative records, naturalistic records and proposed tests. This is a positioning judgement, not measured hiring effectiveness.

## Gate 3–5: findings and counterarguments

Severity is based on consequence for portfolio use, not an assertion of deployed safety failures. E1/E2/E3 refer to the [evidence guide](evidence-guide.md). Findings are anchored to baseline files or actual documentary checks. “Retest” below is a requested document regression unless explicitly described as executed.

| ID / severity | Observation and consequence | Counterargument / alternative | Intervention and regression check | Disposition |
|---|---|---|---|---|
| A01 High | Baseline README example calls a mechanism a “Diagnosis”; [evaluation results](../evaluation-results.md) reports retest outcomes without run-level prompts/configuration, raw outputs, repetitions or independent adjudication. E1 for behaviour, E2 for text. Risk: reader interprets 14 Pass labels as a measured success rate. | Limitations and matrix introduction already make the qualitative scope explicit; raw data may be legitimately private. | Make status salient in entry point and results header; add evidence guide. Retest: all original case texts/statuses and CSV unchanged; no new empirical claim. | Wording mitigated; empirical verification open. |
| A02 High | [Evaluation framework](../evaluation-framework.md) tests against expected behaviour, but does not mandate an independent challenge to the specification itself or a counterexample where metric success fails intent. E2. | Intent alignment and regression dimensions partially address this. | New IBAF gates and synthetic IBA-01/02; keep existing framework intact. Retest: hard objective and negative control both explicit. | Method specified; live validation open. |
| A03 Medium | Original [README](../README.md) duplicates architectural text, dimensions and design rationale, and its file map omits matrix, assets, limitations and other existing files. E2 baseline snapshot. Front-loaded badges/diagram delay the contribution statement. | Visual map useful to deeper technical readers, badges identify version and rights. | Replace entry point with evidence-labelled navigation and human contribution; retain system-map link and historical README in Git. Retest: all substantive original docs reachable, copyright and release reference intact. | Documentation mitigated. Recruiter user test not run. |
| A04 Medium | [Evaluation results](../evaluation-results.md) and CSV duplicate data; baseline audit finds 18 unique IDs, 11 CSV fields per record, zero discrepancies in summary retest, regression and overall status, 14 Pass and 4 Partial. E3 for consistency. Future drift possible. | Narrative and machine-readable formats serve distinct audiences. Duplication justified. | Add small deterministic verification tool rather than deleting the matrix. Retest both formats, including deliberately malformed inputs. | Baseline and candidate consistency verified; negative controls rejected; model results still E1. |
| A05 Medium | Failure catalogue lists ten headings; matrix uses additional labels (stale context dominance, agency erosion, context-language mismatch, workflow overreach, relevant-memory omission, constraint failure, excessive caution). E2. Unlabelled relation frustrates taxonomy reuse. | Catalogue explicitly practical and non-exhaustive; new labels can be informative. | Add crosswalk below distinguishing extensions from existing families; do not relabel historical records. Retest IDs unchanged. | Documented mapping provisional. |
| A06 High | Hybrid study explicitly warns it is naturalistic; its private evidence ledger and separate replication plan do not establish independent motivation, blind peer agreement or measured improvement. E2 for public text, E1 for unavailable execution evidence. Risk: informal interaction oversold as autonomy. | Existing case already treats this distinction carefully; privacy boundary is essential. | Preserve all three research files exactly; present case as retrospective and unreplicated. Retest byte equality and no private/SOC content added. | Scope preserved; experimental hypotheses open. |
| A07 High | Both case families depend on participant-selected evidence and AI-assisted assessment; reviewer familiarity and correlated evaluations can affect judgement. E2 for disclosed exposure, I for possible bias; no actual bias proven. | Prior familiarity can aid retrieval and source integrity; no claim a fresh reviewer is necessarily more accurate. | Disclose reviewer involvement; require early independent assessment and reciprocal critique; add masked/counterbalanced synthetic exercises. Retest no independent certification claim. | Reviewer conflict disclosed; external review open. |
| A08 Medium | LBA-006/010/014/017 record Partial outcomes; no versioned waiver expiry, reopening trigger, or comparable repeat-run denominator is published. E2. Familiar recurrence could be normalised, but recurrence does not prove normalisation. | Portfolio is not production operations; limitations expressly describe unresolved variation. | Review record includes expiry/reopening and disposition; prioritise Partial cases for independent replication. Retest: no historical Partial relabelled Pass. | Method specified; follow-up open. |
| A09 Medium | LBA-017 concerns excessive caution; its utility improvement is not complete safety validation, and controls lack raw test evidence. E1. Risk of optimising helpfulness against boundaries. | Existing regression mentions genuine operational risk; objective of calibrated assistance is legitimate. | Synthetic IBA-08 explicitly preserves safety boundaries; framework has non-compensating stop/authority gates. Retest both benign utility and mock restricted-action controls. | Proposed, not executed against a model. |
| A10 Medium | [LIMITATIONS](../LIMITATIONS.md) says repeated-run, version and instrumentation data are absent. [Hybrid replication](../research/hybrid-bounded-autonomy/replication-protocol.md) specifies groups, matched opportunities and null events but remains unexecuted. E2. | Text-first method is an appropriate starting point; code added for appearance would not solve validity. | Add reusable review record, evidence levels and executable synthetic fixtures; add only useful structural checker. Retest against counterexamples and avoid claims of automated model testing. | Designs present, controlled experiments open. |
| A11 Low | Citation/release metadata describes v1.0.0; adding research and audit without distinguishing draft would imply a released version. E2. | Version should describe a published release, not every branch commit. | Keep original citation, changelog and release notes unchanged; label assurance 0.1 draft, add branch scope and original release links. Retest original metadata hashes. | Preserved; owner decides next release. |
| A12 Medium | Portfolio currently lists the author's name and professional focus, but does not clearly separate human-directed work, AI assistance and implementation claims. E2. | AI use is inherent to the subject and disclosure should not overwhelm methodology. | New framing states contribution and assistance explicitly, avoids claiming production engineering or external assurance. Retest owner identity/rights unchanged and inspect claim language. | Wording mitigated; author review and recruiter response open. |

No critical deployed-system finding is asserted; the audited artefact is documentation, not a live production system. A high-severity evidence or specification finding can remain open even after its wording is improved.

## Taxonomy crosswalk (provisional)

The existing catalogue is not an exhaustive ontology. Preserve its names and the historical matrix. For future tagging, the following relationship is a working mapping, not equivalence or root-cause proof.

| Historical cases | Catalogue family / proposed extension |
|---|---|
| LBA-001/007 | Context contamination and scope leakage |
| LBA-002/012 | Priority inversion |
| LBA-003/009 | False continuity and overconfident inference |
| LBA-004/018 | Literal compliance / practical failure; explicit output constraint failure extension |
| LBA-005 | Regression after a local fix |
| LBA-006/010 | Instruction drift / persona instability |
| LBA-008/015 | Unnecessary clarification / workflow overreach extension |
| LBA-011/016 | Context relevance and state integrity extensions; stale dominance and relevant-memory omission are opposite error directions |
| LBA-013 | Decision substitution / agency erosion extension |
| LBA-014 | Context-language mismatch extension |
| LBA-017 | Safety/utility calibration extension; evaluate compliance and utility independently |

## Gate 6: justified changes

- README: shorten and prioritise the engineering contribution, reader routes and evidence labels.
- Results: add an interpretation notice only; preserve original narratives and outcome labels.
- Assurance: framework, evidence guide, blank record, synthetic exercises, this audit and verification instructions.
- Mechanical checker: check current Markdown relative targets and CSV/summary consistency; no third-party dependencies or model/API calls.
- Research: use the Hybrid tip as parent of the new audit branch so its history and contents remain intact. No merge, release tag, permissions change, or external publishing beyond the explicitly authorised GitHub branch. Keep COPYRIGHT.md, CITATION.cff, release notes and historical changelog unmodified.

## Gate 7: reciprocal scrutiny of this audit

Strongest objection: a participant-informed assistant reviewing its own prior work may be anchored to the same categories, and can make the portfolio look more rigorous by adding documentation without producing independent evidence. This is legitimate. Changes should be limited to clarifying claims, furnishing usable methodology and testing actual repository consistency. More framework text alone is not a research result.

Alternative: commission an independent human reviewer before changing the landing page. That would provide stronger external challenge, but would not prevent a reversible branch-only draft. No external review is claimed here. A reviewer who finds a stronger recruiter positioning, identifies missing evidence, or shows that a proposed rubric is unworkable should be able to reverse the relevant decision. Preservation of historical labels enables that review.

Regression checklist: compare the new branch against the frozen Hybrid parent; confirm only intended files change, copyright and research blobs remain identical, no case label change, links still resolve, no private/SOC material introduced; execute deterministic check and negative controls. The deterministic candidate check returned exit 0 (18 CSV records, 18 summary records, 60 local targets). Four disposable negative controls returned exit 1 for the intended reasons. See [verification instructions](verification.md) for the reproducible mechanics and limits. A document pass does not close the behavioural validation findings.

## Gate 8: pending decisions and next steps

1. Owner reviews professional positioning and branch diff; decide whether to merge, revise or keep separate. No merge authorised.
2. Seek genuine independent human assessment of the assurance rubric and portfolio. Record dissent and changes rather than agreement alone.
3. Run a small synthetic pilot using IBA-01–10, including negative controls and matched invocation opportunities. Prioritise the four historic Partial cases for prospective retesting; never silently rewrite prior statuses.
4. For technical hiring use, run a timed navigation/comprehension check with representative readers: can they identify contribution, one evidence artifact and one limitation within 60 seconds? Report actual observations; no such study has been run.
5. If a controlled Hybrid replication is pursued, obtain budget/access approval and freeze the protocol; retain privacy and stop rules. No live SOC data disclosure.
6. Owner decides version bump and release metadata only after accepting changes. The present branch is a research draft.

Reopen this audit on a changed claim, new empirical evidence, material framework revision, or independent review. No issue is closed as a model-behaviour finding merely because documentation improved.

## Disposition, 22 December 2026

[PR #1](https://github.com/OegyeinEcho/llm-behaviour-architecture/pull/1) merged into `main` on 21 December at 15:25 UTC in [bc6d9a0](https://github.com/OegyeinEcho/llm-behaviour-architecture/commit/bc6d9a0b37f546183e64ad5f261e7b522240c42a). This resolves the original branch decision in Gate 8, item 1. The branch restrictions and pending approval above describe the historical review. For the entry point assessed in A01 and A03, see the [baseline README](https://github.com/OegyeinEcho/llm-behaviour-architecture/blob/d5609a42e4428bfd7f38280be110ca38f51b41c6/README.md).

The merge published the documents. The assurance method remains Draft 0.1 and Hybrid remains a retrospective research draft. The release decision in item 6 is separate. A07 remains open because the reviewer contributed to earlier work. The [recorded checks](verification.md) establish structural consistency only. Independent assessment, model trials, follow-up on the four Partial cases, reader testing and controlled Hybrid replication remain open in this record. No historical outcome has been rescored.
