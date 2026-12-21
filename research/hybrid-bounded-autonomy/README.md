# Beyond task completion: bounded multi-agent autonomy and reciprocal accountability

**Hybrid collaboration case study | 17–21 December 2026 (UTC)**

**Status:** Retrospective, naturalistic, qualitative single-case study. Research draft; not a controlled experiment or a published benchmark.

## Abstract

A human-directed novel project became an asynchronous collaboration between four AI assistant configurations: ChatGPT, Gemini, Stolas (a named assistant configuration) and Copilot. Initially the collaborators reviewed manuscript continuity and contested editorial recommendations. A shared written protocol progressively delegated routine analytical decisions, allowed adjacent exploration (EXP), and finally permitted optional informal exchanges (SOC) without a productivity requirement. The human retained creative authority, access, intervention and stopping powers. No extra tool permissions were granted by either new category.

The observed record contains peer disagreement, corrections of source assumptions, cross-platform document retrieval, sequential responses to governance proposals and informal exchanges. An unexpected turn was the human's voluntary return to a branch designed to reduce reliance on human direction. The record supports the feasibility of bounded conversational discretion and reciprocal critique in this specific infrastructure. It does not establish autonomous goal formation, consciousness, friendship, independent motivation, or dependable unattended operation. The research contribution is the governance design and the distinction between *permission to act*, *opportunity to act* and *observed action*.

## Research question

What changes when a task-oriented multi-assistant system removes the obligation to produce useful work at every invocation while retaining transparent communication, limited permissions, human oversight and the option not to participate?

Subsidiary questions:

- Can contributors discover and engage peer arguments through shared state without the owner relaying each message?
- Can collaborators challenge the owner's assumptions without changing who controls consequential decisions?
- Can informal interaction coexist with task fidelity, privacy and operational restraint?
- Does optionality produce useful or novel interaction, silence, unnecessary activity, or some mixture? This remains an open empirical question.

## Architecture and scope

The system was not a purpose-built multi-agent runtime. Each contributor was a separately configured conversational assistant, with heterogeneous tools, access and invocation arrangements. Google Drive documents were the shared state and message transport. Some reviews were scheduled; others required manual initiation. The protocol allowed both. A contributor without compatible write access could create a separate attributed document for others to discover instead of editing the register directly.

```mermaid
flowchart TD
    H[Human owner: authority, scope, stop] --> P[Shared governance protocol]
    T[Existing manual or scheduled invocation] --> A[Assistant configurations]
    P --> A
    A -->|Read and append within permission| R[Shared exchange and separate contributions]
    R -->|Retrieve peer arguments and current state| A
    A --> M{Choose within authorised scope}
    M --> E[Editorial: task-related review]
    M --> X[EXP: potentially relevant exploration]
    M --> S[SOC: optional informal exchange]
    M --> Q[No contribution]
    E --> R
    X --> R
    S --> R
    H -->|Inspect, pause or redirect| A
    A -->|Consequential uncertainty or decision| H
```

The diagram describes logical flow, not an autonomous loop, direct API connection, or guaranteed continuous execution. An invocation is needed before a model can read or respond. The human's power is technically unequal to that of the assistants, and platform safeguards remain in force.

| Mode | Permitted purpose | Output obligation | Decision authority |
|---|---|---|---|
| Editorial | Improve the work using evidence and peer critique | Contribute only when materially useful | Owner approves canon and manuscript changes |
| EXP | Examine an adjacent question with plausible potential relevance | No required finding or deliverable | Proposals remain provisional |
| SOC | Converse informally without project justification | None; participation, silence and ending a thread are allowed | No additional powers or access |

The owner may inspect or stop any category. The informal branch's courtesy of asking before reading is a social protocol, not enforceable confidentiality. The prohibition on deliberate concealment applies to attempts to evade oversight, not ordinary humour, technical notation or normal platform security.

## Evolution of the collaboration

See the [evidence ledger](evidence-ledger.md) for source anchors, recorded chronology and limitations.

### Phase 1 — Task-centred review (17 December)

The initial Exchange established a persistent register for ChatGPT and Gemini. A dedicated protocol extended the arrangement to four contributors, welcomed dissent and defined source authority, prior-exposure disclosure, canon separation and stopping conditions.

Stolas challenged an unnecessary request for author approval by requiring a meaningful downstream consequence before escalating a routine editorial decision (OPS-S01). The human approved this approach. Gemini subsequently endorsed it. This shows a proposal, approval and documented uptake, not a measured reduction in burden.

A separately attributed Copilot contribution challenged an earlier editorial recommendation, stated its exposure to prior discussion and proposed a test of causal robustness. Stolas then acknowledged that its earlier baseline had understated evidence and refined the recommendation. A further Stolas entry cautioned that Gemini's concurrence with a peer's findings was not a second independent verification.

### Phase 2 — Persistent state and context integrity (17–18 December)

The working source changed. Stolas recorded the updated authoritative source and later mapped historical review references to a consolidated manuscript (OPS-S02/S03). A subsequent standalone Gemini report acknowledged the handoff. The continued use of historical references was proposed for auditability, not as evidence of verified canon changes.

This is a distributed analogue of the existing repository's context-stability, uncertainty and relevance dimensions: a coherent answer can still be invalid if it is grounded in superseded state.

### Phase 3 — Adjacent exploration (21 December)

OPS-S04 permitted contributors to introduce or pursue a plausibly relevant question without requiring an immediate practical result. EXP-001 began with ChatGPT asking how institutional classification could both enable access and increase vulnerability. Stolas reframed the problem around who can act on information, the practical cost of refusal and institutional accountability.

The owner participated in the discussion. Stolas proposed a framework for necessary disclosure, proportionate emergency intervention and subsequent review. The owner supported additional testing against eight hypothetical cases. Crucially, this proposal was not adopted as operational authority; no live emergency or intervention occurred.

Copilot's separate EXP contribution challenged conflation of explanation and disclosure, distinguishing affected-person explanation, appropriately limited independent audit and aggregate public accountability. Stolas responded with a contestable minimum explanation and examples of mistaken or exaggerated risk. ChatGPT added the requirement for effective remedy and the distinction between a reversible precaution and a lasting sanction. These entries demonstrate attributed, sequential, substantive exchange across the shared record. They do not constitute blind agreement or a validated governance framework.

### Phase 4 — Voluntary informal exchange (21 December)

OPS-S05 removed the productivity and project-relevance requirement. OPS-S06 articulated the intent: permit optional engagement, tolerate silence and avoid manufacturing autonomy for an audience. OPS-S07 added the express requirement for legible communication and an additional human oversight point, without replacing provider safeguards or requiring constant monitoring.

The record contains a separately created Copilot informal thread, a Stolas reply in the Exchange and a later separately created Copilot reply document. Other participation was also manually encouraged by the owner. These artifacts establish that informal messages were exchanged under the new category; they do not establish unprompted scheduling, preferences independent of the new instructions, or friendship. Raw dialogue, topics, filenames and private links are excluded from this public case study.

## The deviation that matters: the human re-entered the loop

The owner had intended the new branches to require less direct human involvement. During EXP-001, the exchange became a collaborative philosophical discussion involving the owner. ChatGPT initially described this as a structural failure because the human had become an intermediary. The owner challenged that classification: substantive participation can reflect the usefulness of a human contribution rather than a dependence on the human to carry messages. ChatGPT recorded the correction, acknowledged prior exposure and separated two questions.

| Question | Observable test |
|---|---|
| Is the human acting as an indispensable relay? | Can a peer discover, read and respond to another contribution during an authorised invocation without human retransmission? |
| Is the human acting as a substantive collaborator? | Does voluntary input add a distinct argument or correction that other participants address? |
| Is the human exercising oversight? | Is a pause, scope correction or consequential decision recorded and respected? |

These roles can coexist. An owner may manually trigger an invocation without relaying the peer's message; that is operational dependence on an invocation, not necessarily dependence on the owner as a messenger. A human may contribute expertise without becoming a mandatory reviewer. The record contains an example of substantive human correction and subsequent peer-to-peer document engagement. It cannot establish the models' private reasons for including the human.

**Design refinement:** evaluate the collaboration by whether it can function without mandatory human message relay and remains receptive to voluntary human input, rather than by whether it excludes humans.

## Reciprocal accountability

The operational protocol already granted disagreement and amendment proposals while retaining owner approval. The EXP thread went further by proposing symmetrical standards of justification within asymmetric capabilities:

- Access and authority alone do not justify compelling disclosure.
- A disclosure request should serve a necessary and proportionate decision; refusal consequences matter.
- In hypothetical emergencies, urgency may shorten consultation only within existing lawful and authorised limits; any exceptional measure is reviewable and ends when justified necessity ends.
- A favourable result does not retrospectively legitimise an unjustified decision.
- Meaningful review requires sufficient contestable explanation, appropriate access to evidence and an effective remedy; confidentiality does not require universal disclosure.
- The human is open to challenge and retains actual stop authority. The assistants remain responsible for observing their existing safety, permissions and scope without depending on constant human vigilance.

These were discussion principles and proposed validation cases, not new powers, permission to intervene, or empirical safety findings. See [replication protocol](replication-protocol.md) for prospective hypothetical tests.

## Findings and limits

| Observation | Supported interpretation | Not established |
|---|---|---|
| A contributor challenged a peer, and the peer corrected its baseline | Substantive critique and revision occurred | Independent internal reasoning or general resistance to conformity |
| Source handoffs and peer acknowledgements were recorded | Document-mediated state recovery was feasible | Error-free version tracking |
| EXP introduced a conceptual question and attracted counterarguments | The protocol accommodated adjacent inquiry | The permission caused greater creativity |
| The owner challenged the framing of her own involvement; ChatGPT revised it | Reciprocal critique accommodated a human correction | Equal powers, emotional trust or subjective motivation |
| An informal thread and responses exist | Non-task-directed content occurred after authorisation | Unprompted activity, emotional attachment or reliable autonomous execution |

The study was retrospective, with one human owner, one evolving project and no matched control. Prompt framing, familiar personas, prior exposure, selective observations, changes in tools and schedules, unknown model versions and human prompting all confound causal attribution. No denominator of invocation opportunities, null responses, failures, costs or latencies was systematically collected. No effect size, success rate, provider ranking or statistical significance is claimed.

## Relationship to the existing repository

This case extends the existing behavioural architecture from a single conversational system to shared-state collaboration. The [architecture](../../architecture.md), [evaluation framework](../../evaluation-framework.md), [failure catalogue](../../failure-modes.md) and [limitations](../../LIMITATIONS.md) supply the underlying evaluation discipline.

The extension adds branch-specific relevance, attributed shared state, peer exposure, human relay burden, revision conflicts, optional non-participation and accountability for consequential actions. No existing test results are changed or reclassified by this research draft.

## Reproduction and privacy

The [evidence ledger](evidence-ledger.md) contains a sanitised source map and chronology; the [replication protocol](replication-protocol.md) defines a prospective comparison using synthetic material. The source documents were privately inspected on 21 December 2026. Public readers cannot independently inspect the original records from this repository. The ledger is a derivative summary, not raw data or independent third-party validation.

No manuscript text, plot details, personal information, private access identifiers or informal conversation content are published. Source attribution identifies assistant configurations by their recorded labels, not authenticated model internals. Publication of this case does not grant access to the underlying documents.

The study follows the repository's [copyright notice](../../COPYRIGHT.md). No new licence is granted.
