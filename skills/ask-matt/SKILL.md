---
name: ask-matt
description: "Choose a workflow at the start of a task whenever the user has not selected one, or when asked which skill to use."
disable-model-invocation: false
---

# Choose a workflow

Match the user's intended outcome to the smallest useful workflow. A clear implementation request can be handled directly; it does not need an interview or planning chain.

- Explain existing code or its history: `explain` or a direct answer.
- Diagnose a difficult failure: `diagnosing-bugs`.
- Implement a defined task: do it directly; use `tdd` when test-first work is requested.
- Review a change: `code-review`.
- Explore an uncertain decision: `grilling`; include `domain-modeling` when terminology or an ADR needs updating.
- Explore a major unselected visual direction: `prototype`. Specific UI edits and approved designs proceed to implementation.
- Capture a discussed plan: `to-spec`; split a large plan with `to-tickets`.
- Plan long work that spans sessions and open decisions: `wayfinder`.
- Build or polish UI: `emil-design-eng`; choose a visual direction with `taste-skill`.
- Ship or look after a PR: `pr`, `babysit-pr`, `takeover` or `modernize`.

Check the current skill catalog before referring to a skill or tool. Suggest explicit-only skills for the user to invoke; do not silently activate optional design modes. Do not require context clearing, multiple agents, commits or a PR unless the task calls for them.
