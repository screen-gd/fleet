---
name: why
description: Investigate historical intent behind code or a design choice, with source
  evidence and explicit uncertainty.
disable-model-invocation: true
---

# Investigate intent

Answer the question without editing code unless the user requests a change.

1. Read the relevant current source, nearby comments, Git history, and associated issues or decisions. Start with the narrow record likely to answer the question.
2. Discover additional authorized service sources through Executor when they materially help. Use the actual repository host and tools; do not assume every project has GitHub, Slack, or an observability account.
3. Distinguish documented motivation from an inference based on the implementation. Keep contradictory evidence and state what could not be checked. For a substantial investigation, consult `references/epistemics.md` for confidence labels and citation checks.
4. Explain the constraint, the chosen tradeoff, the rejected alternatives when documented, and why the current shape follows. Cite the source or commit.

Broad independent source coverage may use authorized delegation. A narrow historical question does not require a panel or querying every evidence category.
