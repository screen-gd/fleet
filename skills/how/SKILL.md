---
name: how
description: "Explain code flow, architecture, or ownership when asked for a walkthrough."
disable-model-invocation: true
---

# Explain the code

Answer the question from the relevant source files. Keep this read-only unless the user also requests a change.

1. Find the entry point and follow the data or calls far enough to answer the question. Consult domain docs only when they explain a relevant convention.
2. Explain what triggers the behavior, what decisions it makes, and where the result goes. Cite the few files that support the answer.
3. For historical rationale, check nearby comments, commits or an associated issue when useful. Label inferences and gaps. Expand the search only if needed.
4. If a critique was requested, report concrete weaknesses separately from the explanation, with impact and evidence. Use `references/critique-rubric.md` only for a substantial architecture critique.

Handle narrow questions directly. For a broad independent investigation, use available delegation tools only when permitted and useful. Follow the project's model allowlist; if no permitted model is available, work locally. Do not require a separate explainer or model panel.

Finish when the requested behavior or ownership is explained with evidence. More detail is warranted by the question, not a fixed report template.
