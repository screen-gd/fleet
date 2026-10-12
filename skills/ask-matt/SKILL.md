---
name: ask-matt
description: "Suggest a relevant installed skill or workflow when explicitly asked."
disable-model-invocation: false
---

# Choose a workflow

Match the user's intended outcome to the smallest useful workflow. A clear implementation request can be handled directly; it does not need an interview or planning chain.

- Explain existing code: `how` or a direct answer.
- Diagnose a difficult failure: `diagnosing-bugs`.
- Implement a defined task: `implement`; use `tdd` when test-first work is requested.
- Review a change: `code-review`.
- Explore an uncertain decision: `grilling`; include `domain-modeling` when terminology or an ADR needs updating.
- Explore a major unselected visual direction: `prototype`. Specific UI edits and approved designs proceed to implementation.
- Capture a discussed plan: `to-spec`; split a large plan with `to-tickets`; implement dependent tickets with `implement-spec` when useful.
- Plan work that spans sessions and unresolved decisions: `wayfinder`.
- Capture working preferences: `automate-me`.

Check the current skill catalog before referring to a skill or tool. Suggest explicit-only skills for the user to invoke; do not silently activate optional design modes. Do not require context clearing, multiple agents, commits or a PR unless the task calls for them.
