# Andreea Sackman

**AI Behavioural Architecture & Evaluation**

Self-directed AI practice since 2023 · LLM evaluation · AI quality assurance · Context engineering

I design tests for long-context conversations, classify failures and challenge the criteria used to judge AI responses. In [Hybrid](research/hybrid-bounded-autonomy/evidence-ledger.md), I challenged an AI reviewer’s conclusion that my participation showed a failure of autonomy. My question was whether collaborators could exchange information without a human forwarding their messages.

## Core competencies and selected projects

| Competency | Decision or evaluation question | Evidence and status |
|---|---|---|
| LLM evaluation and regression testing | Does a fix preserve behaviour that already works? | [18 historical qualitative cases](evaluation-results.md), including four Partial outcomes, and [five reconstructed examples](examples/sanitised-test-cases.md). |
| Prompt and context engineering | My [context framework](architecture.md) separates current instructions from persistent preferences. Which constraints still apply? | [Historical matrix](data/test-matrix.csv), cases LBA-011 and LBA-016. Mechanisms remain hypotheses. |
| Behavioural assurance | Does the acceptance test capture the user's goal? Could evaluator bias mask a failure? | [12 findings from a participant-informed document audit](assurance/repository-audit.md). [Completed consistency checks](assurance/verification.md) cover files and labels. [10 synthetic exercises](assurance/synthetic-exercises.md) are proposed model tests. |
| Human-AI interaction and agent governance | Can participants challenge the owner while the owner retains decision authority? | [Hybrid collaboration](research/hybrid-bounded-autonomy/README.md), a retrospective case study. [Replication](research/hybrid-bounded-autonomy/replication-protocol.md) is proposed. |

## My contribution: human-led systems design

I set the research questions, select tools, challenge assumptions and decide which changes the evidence justifies. AI assists with research, analysis, implementation and documentation.

I set the boundaries for optional exploration and informal interaction in Hybrid. [Evidence ledger entry H12](research/hybrid-bounded-autonomy/evidence-ledger.md) records my challenge to the original autonomy criterion. A reviewer can now ask separately who initiated an exchange, who carried the message and who contributed an idea. The [synthetic exercise IBA-05](assurance/synthetic-exercises.md) illustrates how to test the distinction.

My work complements software engineering. For example, I look for both sides of a context error. A fix that stops an assistant repeating an outdated preference might also make it forget a valid constraint. The two historical cases above illustrate why I would test both directions.

## Applied AI practice since 2023

My work with AI began in mid-2023 to early 2024 as self-directed experimentation with capability, context, limitations and practical problem-solving. I sought to integrate AI into real workflows and adapt its behaviour to the user's needs. This repository formalises that ongoing practice; it is not the starting point.

| Period | Development |
|---|---|
| Mid-2023 to early 2024 | Exploratory learning and iteration: challenge system behaviour, identify limitations, test instructions and adapt assistance to practical objectives. |
| 2024–2025 | Iterative development of a customised personal assistant, including context retention, adaptive communication, structured task delegation and memory organisation. |
| 2025 | Surviving private documentation describes specialised assistant roles, behavioural directives, context optimisation, memory compression and task support. |
| 2026 | Formal behavioural architecture, qualitative evaluation records, cross-platform collaboration research and independent behavioural assurance methodology. |

**Provenance:** The 2023–24 inception is my retrospective account, not a verified original-file timestamp. Surviving assistant documentation contains dates from 2025; several files were subsequently copied or migrated, so their current creation dates do not establish the original inception. The 2026 repository history is inspectable. Earlier personal source records remain private. This is self-directed applied practice, not a claim of formal AI employment, historical priority or controlled validation.

## Technical evidence

[Failure catalogue](failure-modes.md) · [Machine-readable test matrix](data/test-matrix.csv) · [Evaluation framework](evaluation-framework.md) · [Verification tool](tools/check_portfolio.py)

## How the methodology works

The [assurance framework](assurance/framework.md) calls for an independent first pass. The portfolio audit used a reviewer involved in earlier work. External review remains open.

```mermaid
flowchart LR
    A[Challenge objective and acceptance test] --> B[Freeze baseline and evidence]
    B --> C[Independent first-pass evaluation]
    C --> D[Compare alternatives and counterexamples]
    D --> E[Minimal intervention]
    E --> F[Retest and regression]
    F --> G[Record residual risk and dissent]
    G -->|New evidence| A
```

The architecture separates task-local context from persistent state, applies relevance and instruction hierarchy, then evaluates observable behaviour. The assurance layer also asks whether the objective, test design and evaluator are trustworthy. See [design rationale](design-decisions.md) and [evaluation framework](evaluation-framework.md).

## Evidence boundaries

The original 18 qualitative case records report 14 Pass and 4 Partial labels. These are historical case classifications, **not a model success rate**. The public records do not include complete run-level prompts, model/version metadata, raw outputs, repeated trials or independent scoring. The Hybrid study provides a source ledger and [prospective replication protocol](research/hybrid-bounded-autonomy/replication-protocol.md), not a completed controlled experiment.

The assurance framework and synthetic exercises are designs; the repository audit is an actual document/structure review, not a live AI safety assessment. For exact evidence categories and outcome rules see the [evidence guide](assurance/evidence-guide.md) and [limitations](LIMITATIONS.md).

## Repository navigation

- [Five reconstructed examples](examples/sanitised-test-cases.md) and [system map](assets/system-map.svg)
- [Contextual calibration and source credibility](assurance/contextual-calibration.md) (proposed experiment, no results)
- [Assurance review record template](assurance/review-record.md)
- [Repository verification instructions](assurance/verification.md)
- [Original release notes](RELEASE_NOTES_v1.0.0.md), [changelog](CHANGELOG.md) and [citation metadata](CITATION.cff)

**Authorship and execution:** Human-led research and behavioural design; AI-assisted analysis, documentation and implementation. See the [audit disposition](assurance/repository-audit.md#disposition-22-december-2026) for the merge record and open validation work. The portfolio does not claim proprietary model internals, production implementation experience or certified assurance.

## Privacy and rights

No private source transcripts, personal source information, manuscript content or informal collaboration dialogue are published. Synthetic fixtures are clearly identified. Original copyright remains with the author.

© 2026 Andreea Sackman. All rights reserved. No open-source licence is granted. See [COPYRIGHT.md](COPYRIGHT.md).
