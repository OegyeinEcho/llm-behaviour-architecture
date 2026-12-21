# LLM Behaviour Architecture & Independent Behavioural Assurance

**Andreea Sackman | Applied AI systems, behavioural evaluation and context engineering**

I examine whether an AI system is behaving as intended, whether the intended behaviour is itself well specified, and whether a team's evaluation process can detect its own blind spots.

This portfolio is relevant to AI engineering, evaluation, alignment support, product operations and human-AI interaction teams that need a perspective independent of day-to-day implementation. It complements implementation and domain expertise.

## Start here

| Work | Engineering problem | Evidence available |
|---|---|---|
| [Behaviour architecture](architecture.md) and [failure catalogue](failure-modes.md) | Correct-looking responses can conceal context, hierarchy or intent failures. | Conceptual architecture and taxonomy. |
| [18-case evaluation matrix](evaluation-results.md) and [CSV](data/test-matrix.csv) | A targeted fix may introduce a regression elsewhere. | Sanitised/reconstructed qualitative case records with reported retest and regression outcomes; not a verified benchmark. |
| [Hybrid multi-agent study](research/hybrid-bounded-autonomy/README.md) | Shared-state collaboration must balance discretion, accountable authority and human involvement. | Retrospective document-mediated case study; private sources, no control arm. |
| [Independent behavioural assurance](assurance/framework.md) | Long-running teams may optimise the wrong acceptance criterion or normalise recurring defects. | Executable review protocol, [synthetic exercises](assurance/synthetic-exercises.md) and [an applied repository audit](assurance/repository-audit.md). |

## What I contribute

- Translate ambiguous objectives into observable acceptance criteria and identify when the criteria themselves are wrong.
- Analyse context boundaries, instruction conflicts, stale state, uncertainty and human decision authority.
- Challenge consensus, test competing explanations, propose the minimum sufficient intervention and specify regression controls.
- Design evidence-led collaboration and reciprocal review across AI configurations, including limits on discretion and oversight.

The work is human-directed and AI-assisted. The portfolio demonstrates design, evaluation and research documentation; it does not claim proprietary model internals, production implementation experience or externally certified assurance.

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

**AI collaboration disclosure:** this assurance draft was generated with an AI assistant that also contributed to the earlier portfolio work. It applies an independent-review discipline but is not an external, blind or disinterested human audit. External review remains invited through the repository owner's chosen channel.

## Privacy and rights

No private source transcripts, personal source information, manuscript content or informal collaboration dialogue are published. Synthetic fixtures are clearly identified. Original copyright remains with the author.

© 2026 Andreea Sackman. All rights reserved. No open-source licence is granted. See [COPYRIGHT.md](COPYRIGHT.md).
