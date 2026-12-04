# Evidence-led review, readiness, and confirmation

Review checks all 10 core sections and their required fields, the functional-requirement table, appendices, and Version history after the appendices as the final section, outside the 10-section core. Verify its version and date match Basic information. It then assesses whether claims and behavior are needed, coherent, testable, and supported for the intended next use. Headings alone do not establish readiness. If the user asks only for assessment, do not edit. If they ask for changes, continue the shared PRD workflow through approval and saving.

## Review lenses and counterexamples

Review in order of consequence: product value and outcome linkage; user/context clarity; scope and non-goals; behavior, state, rules, and access; failure recovery and trust; grounded quality needs and constraints; observable acceptance; terminology and cross-section consistency.

Try to falsify important requirements with representative cases: no access, malformed input, duplicate action, lost connection, interruption/resume, partial result, or changed dependency. Choose cases that could change product behavior; do not enumerate remote possibilities without value.

## Evidence and findings

For each material finding identify the evidence or ambiguity, why it matters, consequence, and a practical resolution. Distinguish:

- **Confirmed defect**: contradiction/omission demonstrated by PRD or source.
- **Evidence gap**: claim or requirement lacks support.
- **Decision needed**: user intent materially unresolved.
- **Suggestion**: improvement not blocking readiness.

Do not call a preference a defect. Inspect cited sources and say when they do not support the claim. Include counterevidence if it could change the conclusion. A feature in another product is not proof of user need.

When revising an existing PRD, map direct and indirect effects: dependent decisions, capability boundaries, journeys, state, business rules, permissions/data, quality needs, priority, risk, and acceptance. Find obsolete requirements as well as new ones. Protect unrelated edits. Reread before writing; a changed target invalidates review of its prior state.

Prioritize by effect on user value, correctness, trust/safety, rework cost, and whether the next step is blocked. Explain the impact rather than using unsupported severity labels.

## Readiness is not sign-off

- **Draft**: material decisions, evidence, or behavior remain unresolved; not a complete basis for downstream design.
- **Review Ready**: scope and behavior are coherent enough for stakeholder review, with known gaps visible.
- **Design Ready**: agreed scope and core behavior are detailed enough for downstream design/estimation. Technical design and implementation details remain outside the PRD.

These describe document readiness only. None authorizes a write or means user approval. A document is not ready merely because it has all headings. An explicit deferral is acceptable only if impact is understood and it does not block the stated next use. Otherwise the document remains Draft or the relevant work is blocked. “TBD” cannot conceal a material dependency.

## Readiness for the next stage

Assess readiness against the user's stated next use (stakeholder review, product/design work, estimation, or implementation handoff), not against an abstract idea of a complete PRD. For each unresolved decision, assumption, or evidence gap, state briefly:

- what remains unknown and which requirement, flow, user promise, or acceptance condition it affects;
- whether it changes product scope, user-visible behavior, access/trust, or a material quality promise;
- whether it blocks the stated next stage, can be safely decided in that stage, or can remain open without changing the promise;
- the consequence and the smallest useful resolution or validation step.

Do not treat every missing interaction detail as a product decision. Recommend leaving details to design or implementation when they do not change user outcomes, business rules, access boundaries, or acceptance. Conversely, do not defer a product promise such as account ownership, data retention, recovery, or deletion merely because implementation will happen later. Keep such unresolved commitments explicit and lower readiness when they block the stated next use.

For development or estimation handoff, check that the agreed scope and non-goals, core end-to-end journeys, ownership/access boundaries, important state transitions and business rules, meaningful failure/recovery behavior, and observable acceptance outcomes are sufficiently clear. Flag gaps by their likely effect on user outcomes, trust, rework, or estimation. Do not fill them by prescribing architecture, storage, APIs, frameworks, or arbitrary numeric quality targets. If the user has not stated the next stage, give a readiness assessment for review and name what would need resolution before design or estimation; do not imply that a PRD alone authorizes implementation.

## Optional independent review

For complex or risky work, if sub-agents are available and authorized, the main agent may delegate bounded independent research or skeptical review. Provide only relevant PRD/evidence; ask for counterexamples and source verification, and withhold a suspected answer when independence matters. Do not delegate ordinary simple work automatically.

The main agent owns user communication and any write. It checks returned evidence at source, seeks counterevidence, resolves conflicts, and fills gaps. A sub-agent cannot approve or modify the PRD. Do not recurse. If unavailable or unsuitable, self-review; state when no independent review occurred if relevant.

## Present, confirm, save

Before saving a new or revised PRD, show the complete proposed document, including the proposed version-history entry. The user can request changes, disagree, pause, or cancel. Re-review material changes and repeat confirmation. If the user explicitly chooses approval from a review summary, include the proposed version-history entry with the agreed scope, key behavior, exclusions, assumptions/deferrals, and material risks, then obtain explicit agreement to that summary as the approval basis.

Require explicit approval of content and consent to save. “Looks good” is sufficient only if its referent is unambiguous and it clearly approves saving; otherwise clarify. Interview answers or “continue” do not approve the document. If approved content materially changes or a concurrent edit affects it, obtain approval again.

After approval, write only the agreed `PRD.md` and verify the written content against approval. Report the actual path, readiness assessment, and meaningful limitations. Do not describe readiness as sign-off.
