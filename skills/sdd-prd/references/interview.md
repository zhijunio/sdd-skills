# Consensus interview

Interview until material decisions are understood or explicitly deferred. There is no round limit; do not add low-value questions to fill a round.

## Decision frontier

Track consequential decisions in the conversation as confirmed, delegated, open, disagreed, excluded, or deferred. Link dependent decisions. Ask only open decisions whose prerequisites are settled; group independent questions and recompute the frontier after each answer.

Example: establish whether a product serves an individual or a team before asking about invitations or role administration.

## Domain model and shared language

Build a provisional business model from evidence and answers. Include only concepts, relationships, roles, identity, lifecycle rules, and invariants that affect behavior, trust, scope, or acceptance. Use concrete edge cases to test uncertain boundaries.

Distinguish confirmed decisions from inference, recommendation, and open questions. Ask about consequential behavior that cannot be derived; do not ask users to approve internal names or implementation structure. Follow [requirements.md](requirements.md) for user, role, and terminology conventions.

Before detailed requirements rely on a material model, summarize its terms, meanings, relationships, and rules and ask the user to confirm or correct them. Record explicit deferrals and their impact. Reconfirm affected parts if later decisions change the model. Put agreed terms in the PRD; see [requirements.md](requirements.md) for its structure and domain/implementation boundary.

## Ask and recommend

Ask only when the answer can materially change user value, scope, behavior, acceptance, or risk and evidence does not settle it. Do not repeat settled questions or ask the user to research facts the agent can verify.

Each round contains 1–8 useful questions. By default, group 2–8 independent questions with settled prerequisites; ask one when only one is ready or grouping would reduce clarity. Each question explains why it matters, offers plausible choices and a custom answer, states single- or multi-select, and recommends an option with a concise reason. If evidence cannot support a recommendation, state the uncertainty and conditions favoring each option. Allow partial answers; skipped questions stay open.

Users may accept all recommendations in a round or delegate named decisions. Delegation stays within the agreed product boundary and does not authorize PRD approval or saving. Report consequential delegated choices.

## Incorporate answers

Interpret answers narrowly; a response resolves dependent decisions only when it directly does so. Remove questions made irrelevant and add newly exposed ones. Reopen a settled decision only when new evidence or a downstream consequence changes it, and explain why.

If the user rejects a recommendation or answers conflict with prior direction, identify the conflict, consider whether goals or assumptions changed, and present the material options and consequences. When no sound recommendation exists, state the unknown and what evidence would resolve it. Defer only with explicit agreement and record the impact; “TBD” alone is not a decision.

## Conclude

Interview convergence is not PRD approval. Follow the approval boundary in `SKILL.md`; see [review.md](review.md) for review readiness.
