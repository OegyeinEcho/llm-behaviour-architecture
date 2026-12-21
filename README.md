# LLM Behaviour Architecture & Independent Behavioural Assurance

**Andreea Sackman | Applied AI systems, behavioural evaluation and context engineering**

I examine whether an AI system behaves as intended, whether that intention is correctly specified, and whether the evaluation process can detect its own blind spots.

**My professional value is knowing what to investigate, when further evidence is needed, where and how to obtain it, which tools to apply, and how to judge and integrate the results.** Knowing how to write code and knowing how to direct, challenge and evaluate a system are equally valuable, complementary capabilities. Neither substitutes for the other.

## Applied AI practice since 2023

My work with AI began in mid-2023 to early 2024 as self-directed experimentation with capability, context, limitations and practical problem-solving. I sought to integrate AI into real workflows and adapt its behaviour to the user's needs. This repository formalises that ongoing practice; it is not the starting point.

| Period | Development |
|---|---|
| Mid-2023 to early 2024 | Exploratory learning and iteration: challenge system behaviour, identify limitations, test instructions and adapt assistance to practical objectives. |
| 2024–2025 | Iterative development of a customised personal assistant, including context retention, adaptive communication, structured task delegation and memory organisation. |
| 2025 | Surviving private documentation describes specialised assistant roles, behavioural directives, context optimisation, memory compression and task support. |
| 2026 | Formal behavioural architecture, qualitative evaluation records, cross-platform collaboration research and independent behavioural assurance methodology. |

**Provenance:** The 2023–24 inception is my retrospective account, not a verified original-file timestamp. Surviving assistant documentation contains dates from 2025; several files were subsequently copied or migrated, so their current creation dates do not establish the original inception. The 2026 repository history is inspectable. Earlier personal source records remain private. This is self-directed applied practice, not a claim of formal AI employment, historical priority or controlled validation.

## My contribution: human-led systems design

I originate research questions, establish objectives and boundaries, identify flawed assumptions, challenge model reasoning and decide what changes are justified. I use AI as a working instrument for research, analysis, implementation assistance and documentation.

Concrete examples from the [Hybrid case study](research/hybrid-bounded-autonomy/README.md):

- I initiated a persistent cross-platform collaboration and authorised bounded exploratory and informal interaction without requiring productivity.
- I established reciprocal accountability and transparent communication as conditions of that collaboration, while retaining human oversight and existing safeguards.
- When an AI collaborator classified my participation as a structural failure of autonomy, I challenged the criterion. The resulting distinction between substantive human contribution and mandatory human message relay became a recorded design refinement.

This is the engineering contribution I bring alongside programmers: specification challenge, independent-perspective review, context engineering, evaluation design and failure analysis. Long-running teams benefit from a fresh reference point that can question the acceptance criteria as well as the implementation.

## Start here

| Work | Engineering problem | Evidence available |
|---|---|---|
| [Behaviour architecture](architecture.md) and [failure catalogue](failure-modes.md) | Correct-looking responses can conceal context, hierarchy or intent failures. | Conceptual architecture and taxonomy. |
| [18-case evaluation matrix](evaluation-results.md) and [CSV](data/test-matrix.csv) | A targeted fix may introduce a regression elsewhere. | Sanitised/reconstructed qualitative case records with reported retest and regression outcomes; not a verified benchmark. |
| [Hybrid multi-agent study](research/hybrid-bounded-autonomy/README.md) | Shared-state collaboration must balance discretion, accountable authority and human involvement. | Retrospective document-mediated case study; private sources, no control arm. |
| [Independent behavioural assurance](assurance/framework.md) | Long-running teams may optimise the wrong acceptance criterion or normalise recurring defects. | Executable review protocol, [synthetic exercises](assurance/synthetic-exercises.md) and [an applied repository audit](assurance/repository-audit.md). |

## How the methodology works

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
- [Assurance review record template](assurance/review-record.md)
- [Repository verification instructions](assurance/verification.md)
- [Original release notes](RELEASE_NOTES_v1.0.0.md), [changelog](CHANGELOG.md) and [citation metadata](CITATION.cff)

**Authorship and execution:** Human-led research and behavioural design; AI-assisted analysis, documentation and implementation. The assurance draft was generated with an AI assistant involved in the earlier work, so the audit is participant-informed rather than independent external sign-off. Detailed scope and limitations are in the [audit report](assurance/repository-audit.md). The portfolio does not claim proprietary model internals, production implementation experience or certified assurance.

## Privacy and rights

No private source transcripts, personal source information, manuscript content or informal collaboration dialogue are published. Synthetic fixtures are clearly identified. Original copyright remains with the author.

© 2026 Andreea Sackman. All rights reserved. No open-source licence is granted. See [COPYRIGHT.md](COPYRIGHT.md).
