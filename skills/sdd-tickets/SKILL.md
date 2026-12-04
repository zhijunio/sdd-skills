---
name: sdd-tickets
description: Break an approved numbered spec into local Markdown tickets, each declaring its blocking edges.
disable-model-invocation: true
license: MIT
metadata:
  version: "0.0.1"
---

# To Tickets

Break an approved numbered spec into **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

The approved numbered spec is the source of truth. Do not derive tickets from a PRD, a pending spec, or an issue tracker item.

## Process

### 1. Gather context

Use the spec path from the request; if omitted, find the matching spec under `docs/specs/` and ask only if it is ambiguous. Read its full contents. Require `docs/specs/<NNN>-<slug>.md` with `status: approved` and `approval: approved`; if it is missing or pending, return to `sdd-spec`. Preserve the exact source spec path in every ticket.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Consider refactoring only when it removes a concrete obstacle to the approved behavior. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through the layers the behavior actually touches (for example schema, API, UI, and relevant tests): vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Any necessary refactoring should be a narrowly scoped prerequisite ticket

</vertical-slice-rules>

Give each ticket its **blocking edges**: the other tickets that must complete before it can start. A ticket with no blockers can start immediately.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When batches cannot stay green independently, keep their dependency sequence and add a final integrate-and-verify ticket blocked by each batch.

### 4. Quiz the user

Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets (if any) must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct: does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Iterate until the user approves the breakdown.

### 5. Write the approved tickets locally

Write one Markdown file per approved ticket under `docs/tickets/<NNN>-<feature-slug>/<NN>-<ticket-slug>.md`, where `NNN` is the source spec number. Number tickets from `01` in dependency order (blockers first). Each file's "Blocked by" lists the numbers and titles it depends on, and "Source spec" preserves the exact numbered spec path. Use the per-ticket file template below; never combine multiple tickets in one file. Set new tickets to `TODO`.

<local-ticket-template>

# <NN>: <Ticket title>

**Source spec:** `docs/specs/<NNN>-<feature-slug>.md`

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Status:** TODO

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

</local-ticket-template>
