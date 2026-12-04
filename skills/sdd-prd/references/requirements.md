# PRD structure and content

A PRD records agreed product outcomes, behavior, boundaries, and acceptance. It does not specify technical implementation.

## Fixed PRD structure

Use these 10 core sections in order. Keep the headings and fields; translate their labels to the PRD's language without changing their purpose.

1. **Basic information** — product/feature, date, and version. Do not invent missing values.
2. **Background and problem** — current problem and why it matters.
3. **Goals and measures** — intended outcomes and success metrics.
4. **Users and scenarios** — target users and representative usage contexts.
5. **Scope** — what is included and excluded in this release.
6. **Domain model** — core business concepts/entities and meanings, relationships and constraints, lifecycle states, rules, and invariants. Keep this conceptual, not a database schema.
7. **Functional requirements** — use one row per requirement, grouped by capability or user goal:

   | ID | Requirement | Priority | Acceptance criteria |
   | --- | --- | --- | --- |
   | F1 | … | High / Medium / Low | … |
8. **Flows and rules** — key user flows and relevant interface behavior. For each flow, describe validation, permissions, exceptions, and recovery; reference section 6 for shared domain rules instead of repeating them.
9. **Non-functional requirements** — relevant performance, security, compatibility, accessibility, or other quality needs. If none apply, state “暂无” or its equivalent in the PRD language.
10. **Open questions** — unresolved decisions and their impact, plus explicitly deferred decisions and their agreed impact. Include consequential unvalidated assumptions or risks when they require a decision.

Add appendices only when they help readers use the PRD. A domain terminology list may go in an appendix; avoid duplicating definitions in the body. After the 10 core sections and any appendices, put **Version history** as the final section. It is not part of the 10 core sections and must not appear as section 2. Include version, approval/save date, and a concise summary of each approved change. Follow an existing versioning convention; if none exists, start at 1 and increment by 1 for each approved revision. Before approval, show the complete PRD with the proposed history entry. After approval, save that entry as the approved version. When revising a PRD, preserve prior entries and propose the next entry before approval. If approved content or its change summary changes, obtain approval again. Do not record drafts, rejected proposals, or canceled changes as approved history. Keep the basic-information version and date consistent with the final history entry.

## Product and domain requirements

Trace each important outcome through goals, users, scope, functional requirements, and acceptance. Describe observable behavior: trigger, input, result, and material conditions. Keep outcome measures distinct from requirement-level acceptance criteria.

Use “user” for a human actor when it fits the product language. Roles may describe one user's responsibilities in different contexts; separate an account only when its access behavior differs from the business user. Describe who uses the product in **Users and scenarios**; define business concepts and relationships in **Domain model**.

Keep the domain model distinct from database design. It describes business meanings and relationships, not how data is stored. Do not put tables, fields, keys, indexes, schemas, frameworks, endpoints, infrastructure, or other implementation choices in the PRD. State a relevant external or technical constraint only as its product-level effect.

Describe important flows at the depth their risk requires: initiator, prerequisites, visible outcome, invalid or denied actions, interruption, failure, and recovery. Define domain states and invariants in section 6; describe their effect on a flow in section 8. Do not invent states for completeness.

Prioritize by user consequence, dependency, risk, and evidence. Use high/medium/low in the requirement table; explain priority by user impact and release needs. State exclusions in **Scope**.

## Quality and acceptance

Include quality needs only when they affect user value or a real constraint. Ground measurable targets in evidence and specify measure, conditions, and observation boundary. Do not invent performance, availability, scale, or compliance targets.

Acceptance criteria must be observable, evaluable, and tied to product value. Cover end-to-end outcomes and material boundary, failure, and recovery paths without duplicating requirements.

## Uncertainty and final review

Distinguish verified facts, current behavior, agreed target behavior, inference, recommendation, assumption, and explicit deferral. Do not state a recommendation or inference as confirmed. A deferral must have user agreement, a known impact, and must not invalidate the promised scope.

Before presenting, check consistency, missing or unsupported states, unclear terms, unowned transitions, ungrounded targets, and outcomes without acceptance. Confirm material model terms are agreed or explicitly deferred. Then follow [review.md](review.md).
