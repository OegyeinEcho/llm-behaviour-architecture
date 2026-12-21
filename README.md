# Andreea Sackman

**AI Behavioural Architecture & Evaluation**

Applied AI practice since 2023 · Human-led systems design · Context engineering

I help AI teams identify behavioural failures, challenge acceptance criteria and improve reliability. My contribution complements software engineering: I identify what needs investigating, locate and assess evidence, select the right tools and evaluate the resulting behaviour.

## Core competencies

- **LLM evaluation & quality assurance:** behavioural tests, failure classification and regression analysis.
- **Prompt & context engineering:** instruction hierarchy, memory relevance and long-context stability.
- **AI behavioural assurance:** specification challenge, evaluator bias and independent-perspective review.
- **Human-AI interaction & agent governance:** collaboration design, user agency and reciprocal accountability.

## Selected projects

| Project | Evidence and contribution |
|---|---|
| [LLM behaviour architecture](architecture.md) | Designed a context and instruction framework; [18 qualitative case records](evaluation-results.md) and [five reconstructed examples](examples/sanitised-test-cases.md). |
| [Independent behavioural assurance](assurance/framework.md) | Developed a specification-challenge methodology, [12 repository audit findings](assurance/repository-audit.md) and [10 synthetic exercises](assurance/synthetic-exercises.md). |
| [Hybrid multi-agent collaboration](research/hybrid-bounded-autonomy/README.md) | Designed cross-platform collaboration and governance; challenged an AI's flawed autonomy criterion, producing a documented design refinement. [Evidence ledger](research/hybrid-bounded-autonomy/evidence-ledger.md). |

Evidence includes reconstructed qualitative cases, a participant-informed document audit and a retrospective case study. See [evidence boundaries](#evidence-boundaries) for validation status.

## My contribution: human-led systems design

I originate research questions, establish objectives and boundaries, identify flawed assumptions, challenge model reasoning and decide what changes are justified. AI assists with research, analysis, implementation and documentation.

In Hybrid, I initiated persistent cross-platform collaboration, authorised bounded exploratory and informal interaction without requiring productivity, and established reciprocal accountability and transparent communication. When an AI collaborator classified my participation as a structural failure of autonomy, I challenged the criterion. The distinction between substantive human contribution and mandatory human message relay became a recorded design refinement.

Knowing what to investigate, when evidence is needed, where and how to obtain it, which tools to apply and how to judge the results is complementary to knowing how to implement the system in code. Neither capability substitutes for the other.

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
