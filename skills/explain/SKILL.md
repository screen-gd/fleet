---
name: explain
description: "Explain how code works or why it is shaped that way. Use for a walkthrough of code flow, architecture or ownership, or to investigate the historical intent behind code or a design choice."
disable-model-invocation: true
---

# Explain the code

Answer the question from evidence. Keep this read-only unless the user also requests a change.

The question is either **how** (what the code does: flow, architecture, ownership) or **why** (the intent behind its shape). Many questions are both; answer the how first, then the why.

## How it works

1. State your interpretation when scope is ambiguous, then explore. Find the entry point and follow the data or calls far enough to answer the question. Consult domain docs only when they explain a relevant convention.
2. Explain what triggers the behavior, what decisions it makes, and where the result goes. Cite the few files that support the answer.
3. If a critique was requested, report concrete weaknesses separately from the explanation, with impact and evidence. Use `references/critique-rubric.md` only for a substantial architecture critique.

## Why it is this way

1. Read the relevant current source for orientation, then the commits and PR discussions that introduced the target and later changes. Use the authors' recorded reasons for motivation. Follow associated issues or decisions when the trail is thin.
2. Discover additional authorized service sources through Executor when they materially help. Use the actual repository host and tools; do not assume every project has GitHub, Slack, or an observability account.
3. Distinguish documented motivation from an inference based on the implementation. Keep contradictory evidence and state what could not be checked. For a substantial investigation, consult `references/epistemics.md` for confidence labels and citation checks.
4. Explain the constraint, the chosen tradeoff, the rejected alternatives when documented, and why the current shape follows. Cite the source or commit.

## Scope

Handle narrow questions directly. For a broad independent investigation, use available delegation tools only when permitted and useful. Follow the project's model allowlist; if no permitted model is available, work locally. A narrow question does not require a panel, a separate explainer, or querying every evidence category.

Finish when the requested behavior or intent is explained with evidence. Label inferences and gaps. More detail is warranted by the question, not a fixed report template.

The other files in `references/` are the upstream pstack prompts and playbooks for `how` and `why`, retained as source material; Fleet's rules govern their use.
