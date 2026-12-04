---
name: sdd-implement-spec
description: "Implement an approved numbered spec and its local ticket graph."
disable-model-invocation: true
license: MIT
metadata:
  version: "0.0.1"
---

You have been provided an approved numbered spec. If it has local tickets, use them as the implementation task graph; each ticket must link to this spec. If it has no tickets and is one bounded task, use `sdd-implement`; if it needs multiple slices, use `sdd-tickets` first.

Complete the spec in the current worktree and follow the project's branch instructions. Do not require an integration branch or issue-tracker setup.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Work serially by default. Use parallel workers only when the user and environment explicitly permit them and the tickets are independent.

## Steps

1. Read the approved spec (`status: approved`, `approval: approved`) and related tickets under `docs/tickets/<NNN>-<feature-slug>/`. Confirm every ticket references the exact `docs/specs/<NNN>-<slug>.md` path and that blocker numbers precede dependent tickets. If no tickets exist, route a single bounded task to `sdd-implement` or a multi-slice task to `sdd-tickets`.

2. (optional) Explore the codebase or relevant external documentation needed by the tickets.

3. Find the **frontier**: tickets with status `TODO` whose blockers are all `DONE`. Resume an `IN_PROGRESS` ticket from an interrupted run after checking its current changes and confirming no worker is still handling it. If all tickets are already `DONE`, continue to review. If pending tickets remain but none are ready, report the blockers and stop.

4. Work through the frontier, serially by default. Mark a `TODO` ticket `IN_PROGRESS`; continue an already-resumed `IN_PROGRESS` ticket. Use the `tdd` skill (or a direct red-green-refactor loop if the host cannot invoke it) and implement its end-to-end behavior. Run relevant checks and mark it `DONE` only when its acceptance criteria pass.

5. Recompute the frontier after each completed ticket. Continue until all tickets are `DONE` or a blocker needs user input.

6. Once implementation is complete, review the changes against the approved spec and ticket acceptance criteria. Use `code-review` when available with a suitable comparison point; otherwise review the current diff directly. Fix accepted findings and rerun relevant checks; return affected tickets to `IN_PROGRESS` while fixing them and to `DONE` after they pass again.

7. Report the spec, completed tickets, checks run, and remaining blockers. Do not commit, push, open a PR, or change branches unless the user or project instructions request it.

