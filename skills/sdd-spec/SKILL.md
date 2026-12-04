---
name: sdd-spec
description: "Turn an approved PRD.md into a numbered behavior spec in docs/specs/: no interview, just synthesis of approved requirements and decisions."
license: MIT
metadata:
  version: "0.0.1"
---

This skill takes the approved `PRD.md`, current conversation context and codebase understanding and produces a spec. Do NOT interview the user; synthesize what you already know and ask only about decisions that block the spec.

The approved `PRD.md` at the project root is the product-scope source; use the user-specified path if they chose another. Read its domain model for business terms, its flows and rules for behavior, and its functional requirements for acceptance. Read related specs from `docs/specs/`. A separate glossary or ADRs are optional; use them only if the project already maintains them. If the PRD is missing or not approved, ask the user to complete `zhijun-prd-creator` first. If new information changes product scope, return to `zhijun-prd-creator` for revision and approval.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain vocabulary from the PRD, plus any glossary the project already maintains, throughout the spec. Respect any ADRs in the area you're touching. Check related specs for prerequisites and ordering.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Use one repository-wide, three-digit sequence starting at `001`. Scan `docs/specs/` and assign the highest existing number plus one; do not reuse gaps or renumber existing specs. If creating related specs together, order them by dependency before assigning numbers so every prerequisite has a smaller number. If an existing prerequisite has a larger number, report the conflict instead of renumbering it. Write the spec to `docs/specs/<NNN>-<feature-slug>.md` with the title `# <NNN>: <Feature>`. Mark it `status: draft` and `approval: pending`, then present it for user review. After explicit approval, mark both values `approved`. Ticket files, if later created by `sdd-tickets`, link to this numbered spec.

<spec-template>

---
status: draft
approval: pending
---

# <NNN>: <Feature>

**Source PRD:** `PRD.md`

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A concise, numbered list of user stories covering the capability without duplicates. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>


## Behavior Decisions

Record the agreed user-visible behavior, business rules, permissions, validation, outcomes, state changes, and relevant constraints. Do not add UI prototypes, domain models, API/interface designs, database designs, or implementation plans.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature. List genuine prerequisite specs by number in dependency order, or write `None`. Do not invent dependencies.

</spec-template>
