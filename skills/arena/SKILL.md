---
name: arena
description: Compare independent candidate solutions when the user asks for an arena,
  competing approaches, or a multi-model comparison.
disable-model-invocation: true
---

# Compare candidates

1. State the question, scope, constraints, done condition, and comparison criteria. Use the requested candidate count and model choices; otherwise keep the comparison small.
2. For an authorized independent comparison, give each worker the same brief, an isolated output location, and explicit file ownership. Use available native or T3 child-task tools, not Cursor-only cloud arguments.
3. Inspect every candidate's actual artifact. Score each candidate against the stated criteria, including correctness, integration cost, interface depth, and the user's intended experience. Note dropouts instead of treating them as passing candidates. For a material disagreement, use an independent reviewer when authorized.
4. Pick a base and name the useful pieces from other candidates. Graft only improvements that pay for their integration cost; keep validation and error handling.
5. Run the focused check for the synthesized artifact. Report the choice, tradeoffs, and remaining uncertainty.

A routine task stays in one agent. Invoking a comparison does not authorize publishing, creating top-level conversations, or browser testing. The current upstream entrypoint is retained in references/source-entrypoint.md as source material; Fleet rules govern its use.
