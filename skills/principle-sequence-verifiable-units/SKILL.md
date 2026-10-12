---
name: principle-sequence-verifiable-units
description: "Group dependent work into units that can be checked before building on them."
disable-model-invocation: true
---

# Verify coherent units

Check a dependent change before building further work on its assumptions. Batch independent mechanical edits when one focused check verifies the batch reliably. Choose the unit by failure risk, not by file count.

Preserve the current branch and user changes. Rebase only when the requested workflow requires it. When commits or PRs are requested, arrange them into reviewable changes and run the relevant final checks once the combined work is ready.
