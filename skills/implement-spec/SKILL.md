---
name: implement-spec
description: "Implement a specification across its dependent tickets."
disable-model-invocation: true
---

# Implement a specification

The deliverable is the behavior described by the spec, including relevant verification. A PR is part of completion only when requested or established by the project workflow.

Read the spec and relevant tickets, identify dependencies, and work on ready tasks. Handle a small spec directly. Use parallel implementers only for independent work that benefits from delegation, with separate file ownership or worktrees and models allowed by the project. An unavailable delegate does not block local progress.

Integrate completed work, check affected behavior, and review the combined diff against the spec. Fix regressions caused by the work. Preserve pre-existing user changes. Clean up only temporary resources created by this run and known to contain no unmerged user work.

Finish when the spec's acceptance criteria pass or a concrete blocker prevents further progress. Do not stop at a scaffold or first implementation when the request includes a working feature.
