# sdd-prd design guide

This guide records why the skill has its current boundaries and structure. `SKILL.md` and the references are the operational source of truth; this guide does not duplicate their procedures.

## Purpose and balance

The skill treats requirements as a shared agreement about user outcomes and observable behavior. A PRD connects a real problem to scope, workflows, rules, and acceptance evidence. Its purpose is to reduce product misunderstanding before design and implementation, not impose a universal product process.

The design preserves depth in research, decision support, modeling, and review while limiting maintenance cost to one skill, four focused references, a concise README, and this rationale. One workflow adapts to the requested outcome: assessment ends with findings, while forming or changing requirements continues through approval and saving. Reduce redundant artifacts and process infrastructure, not the quality of analysis.

## Key decisions

### Consensus before persistence

Requirements encode product decisions owned by the user. Research and recommendations reduce decision effort but do not transfer ownership. When the user wants requirements formed or changed, the workflow separates interview convergence, document readiness, and final approval. The user sees the complete proposed PRD before any write and explicitly approves content and saving. An assessment request ends with findings and does not enter the write path. Pause/cancel leaves no draft behind.

When revising an existing PRD, preserve unrelated content and reread before writing so concurrent edits are not lost. A material change requires renewed approval.

### Dependency-aware interviews

Decisions often depend on prior choices. Asking about details before users or product scope are understood creates wasted questions and hidden assumptions. The interview advances through the current unresolved frontier, groups independent ready decisions, and recomputes after each answer. When multiple material decisions are ready, ask them together; use a single-question round only when one decision is ready or combining would reduce clarity. Unlimited rounds prevent premature closure; 1–8 questions keep each turn manageable without inventing low-value questions. Recommendations and alternatives reduce decision effort while partial answers and explicit delegation preserve choice.

### Domain modeling during discovery

Agreeing on business terms before detailing requirements gives stakeholders and downstream teams a shared language. The PRD distinguishes actors and their responsibilities from business concepts and relationships to avoid treating those as competing models. Interview mechanics live in `references/interview.md`; section boundaries live in `references/requirements.md`.

### Research as a bounded method

The agent verifies facts before asking the user to resolve them. Research stops when more evidence is unlikely to change the decision. Only findings that support the PRD belong in it; exploratory notes are not another deliverable. This maintains provenance without a separate document lifecycle.

### Fixed PRD structure

The 10-section template follows the user's proposed structure, with domain modeling and requirement-level acceptance made explicit. Appendices are optional and follow the 10 core sections; version history comes after any appendices as the final section, outside the 10-section core. The exact outline lives in `references/requirements.md`.

### Product behavior before implementation

Keeping implementation choices out of the PRD leaves those decisions open to downstream design without weakening the product contract.

### Readiness is distinct from approval

Draft, Review Ready, and Design Ready communicate downstream usefulness. They are not consent. Assess readiness for the user's stated next stage and explain which unresolved decisions, assumptions, or evidence gaps affect it, whether they block that stage, and the consequence or smallest useful next step. Product promises such as ownership, retention, and recovery need explicit treatment; low-impact interaction details can remain for design. For development or estimation handoff, check scope, end-to-end journeys, access boundaries, key rules and state changes, meaningful failure/recovery behavior, and observable acceptance without prescribing implementation. A user-approved deferral is acceptable only when its impact is understood and it does not invalidate readiness. “TBD” cannot bypass agreement.

### Optional bounded independent review

Independent review can expose blind spots in complex work, but sub-agents are not required infrastructure. The main agent remains accountable for evidence, counterevidence, communication, approval, and writes. Delegation is bounded and non-recursive; single-agent execution remains complete.

## File responsibilities

| File | Responsibility |
| --- | --- |
| `SKILL.md` | One workflow, durable constraints, relevant references, and approval/write boundary |
| `references/discovery.md` | Problem framing, options, research, evidence, and stop conditions |
| `references/interview.md` | Decision dependencies, question quality, recommendations, disagreement |
| `references/requirements.md` | PRD content and product-level requirements/acceptance |
| `references/review.md` | Evidence-led review, impact, readiness, delegation, confirmation |
| `README.md` | Install and user-facing usage |
| This guide | Rationale and maintenance boundaries |

Keep each operational rule in one primary location. Cross-reference rather than copy whole procedures. Add files only when they support a distinct recurring need that these locations cannot serve cleanly.

## Source inspiration and independence

The interview's dependency-frontier approach was informed by the public `grilling` skill in Matt Pocock's `skills` repository. The repository identifies an MIT license. This skill adopts a general decision-ordering idea without copying its wording, requiring its files, or depending on its tools; it adapts the idea to product discovery, bounded rounds, evidence, consensus, and a strict PRD approval boundary.
