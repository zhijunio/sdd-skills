---
name: sdd-prd
description: Develop product requirements through evidence-led discovery, domain modeling, and user consensus; assess existing PRDs when requested. Use for product scope, behavior, and acceptance.
metadata:
  short-description: Develop product requirements through consensus
---

# sdd-prd

Help define agreed product requirements and assess existing PRDs when requested. Keep the PRD focused on product needs and business language; do not prescribe technical implementation.

## When to Use

Use this skill when the user wants to establish or change product requirements, or assess an existing PRD. Use another workflow for technical design or implementation specifications.

## Principles

- Inspect project evidence before asking questions. Distinguish facts, current behavior, user-approved decisions, inferences, recommendations, and unresolved items.
- Reach agreement on consequential product decisions and domain language before detailed requirements rely on them. Ask in grouped rounds when independent questions are ready.
- Use the fixed 10-section PRD structure in [references/requirements.md](references/requirements.md). Keep each section focused; put optional appendices after the 10 sections and Version history last, outside the 10 sections.
- Model the business, not the database. Record agreed domain terms in the PRD; keep technical implementation out.

## Workflow

1. **Inspect.** Read applicable instructions, the target document if present, and relevant product materials. Identify the requested outcome and preserve unrelated content.
2. **Clarify.** Verify facts and resolve only the product decisions or business terms needed for the request. When developing requirements, read [references/discovery.md](references/discovery.md) and [references/interview.md](references/interview.md) as relevant.
3. **Handle the request.** If the user wants requirements established or changed, agree on consequential decisions and domain language, then draft or revise the PRD using [references/requirements.md](references/requirements.md). If the user asks only for assessment, evaluate the existing PRD and report findings without drafting or editing.
4. **Check.** Review evidence, consistency, coverage, terminology, and readiness using [references/review.md](references/review.md). Assessment-only requests end with the findings.
5. **Confirm and save changes.** For a new or revised PRD, show the complete proposed document, obtain explicit approval of its content and consent to save, then write only the approved version and verify it against that approval.

For product framing, research, and evidence, read [references/discovery.md](references/discovery.md). Load only references relevant to the current task.

## Constraints

- `PRD.md` is the only persistent business deliverable. Do not save drafts, interview records, decision logs, or standalone domain-model artifacts.
- Do not treat these request outcomes as separate modes. Follow the same workflow, doing only the steps needed for the requested outcome; assessment-only requests end after reporting findings and never write files.
- Interview answers, recommendations accepted, and readiness labels do not approve the PRD. Pause or cancellation means no write.
- If the target path already contains a PRD, preserve it. Treat requested changes as revisions; do not replace it with a new document unless the user explicitly asks. Before changing it, reread it, preserve unrelated and concurrent edits, and obtain approval again if approved content materially changes.
- Keep database design and all other technical implementation outside the PRD. State relevant constraints only as product boundaries or observable outcomes.

## Output

- A new or revised PRD: one `PRD.md` at the project root unless the user specifies another path. Match its language to the user and project.
- Assessment only: findings and readiness in the conversation; do not modify files.
- Use the fixed 10-section core in [references/requirements.md](references/requirements.md). Add relevant appendices after section 10 and put Version history after them as the final section; it is not a second or core section. Keep unresolved decisions and accepted deferrals explicit.

## Verification

- Confirm the 10 core sections and required fields are present, the functional-requirement table has ID, requirement, priority, and acceptance columns, and Version history follows any appendices as the final section. Ensure its version and date match Basic information.
- Confirm goals connect to users, scope, requirements, flows, and acceptance.
- Confirm material domain terms and model relationships are agreed or explicitly deferred.
- Check that recommendations are not presented as confirmed decisions and that the PRD contains no technical implementation choices.
- Assess readiness for the user's stated next stage. For material open decisions, assumptions, and evidence gaps, state what they affect, whether they block that stage or can be resolved there, and the consequence or smallest useful next step. Distinguish product commitments from interaction details that can safely be left to design.
- For development or estimation handoff, check scope/non-goals, end-to-end journeys, access boundaries, important rules and state changes, meaningful failure/recovery behavior, and observable acceptance. Report consequential gaps without filling them with technical design or unsupported targets.
- After saving, compare the written file with the approved content and report its path and readiness.
