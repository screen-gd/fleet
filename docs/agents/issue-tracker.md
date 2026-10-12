# Issue tracker: local Markdown

Fleet has no remote tracker configured. Its specs and issues live in `.scratch/<feature>/`.

- Spec: `.scratch/<feature>/spec.md`.
- Tickets: `.scratch/<feature>/issues/NN-<slug>.md`, one file per ticket.
- State: `Status:` near the top, using `triage-labels.md`.
- Dependencies: `Blocked by: NN, NN` near the top.
- Comments: append beneath `## Comments`.
- Publishing to this tracker means writing the appropriate local file.

Wayfinder maps live at `.scratch/<effort>/map.md`. Decision tickets use the same numbered issue files, with `Type: research`, `prototype`, `grilling`, or `task`. Claim an open, unblocked ticket before working; resolve it with an `## Answer` and add a short linked decision to the map.

Other repositories keep their own tracker conventions. Fleet does not redirect product issues here.
