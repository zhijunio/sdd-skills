---
name: sdd-implement
description: "Implement one approved numbered spec or local ticket with focused TDD."
disable-model-invocation: true
license: MIT
metadata:
  version: "0.0.1"
---

Implement one bounded change described by the user, an approved numbered spec, or a local ticket.

For a spec, read `docs/specs/<NNN>-<slug>.md` and confirm `status: approved` and `approval: approved`. For a ticket, read `docs/tickets/<NNN>-<feature-slug>/<NN>-<ticket-slug>.md`, state its title and source spec before starting, and confirm its source spec is approved, the ticket is unblocked, and its status is `TODO` or `IN_PROGRESS` from an interrupted run. If another worker is actively handling it, do not duplicate the work.

Mark a `TODO` ticket `IN_PROGRESS` when work starts. Use the `tdd` skill at the agreed seams; if the host cannot invoke it, follow a red-green-refactor loop directly.

Run focused checks as you work and broader project checks when the change warrants them.

Review the changes against the approved behavior and acceptance criteria, or the user's request for a direct bounded change. Use `code-review` when it is available with a suitable comparison point; otherwise review the current diff directly.

Mark the ticket `DONE` only after its acceptance criteria and relevant checks pass. Do not commit or push unless the user asks.
