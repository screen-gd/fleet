---
name: figure-it-out
description: Plan and execute a large migration or multi-part task when a narrower
  workflow does not cover the requested outcome.
disable-model-invocation: true
---

# Design the needed workflow

1. Ground the outcome, boundaries, unknowns, and a checkable definition of done. Read current code and state before choosing a sequence.
2. Design the smallest phases that resolve the risky unknowns first. Use Matt's codebase-design or prototype only when a real shape or design decision needs exploration.
3. Build or reuse the focused verification path needed for each phase. Preserve existing behavior, validation, and error handling while changes integrate.
4. Execute one verifiable unit at a time as an experiment: state the hypothesis, make the smallest useful change, check the real result, and retain it only when it advances the outcome. Measure performance changes against the same baseline when performance is the goal. Delegate only genuine independent work with named ownership.
5. Keep a local decision trail through show-me-your-work when the task is long or will be reviewed after an absence. Commit or publish it only when requested.
6. Verify the complete requested outcome and report what remains open. An inconclusive check stays inconclusive.

Apply Fleet's runtime guide instead of a mandatory Cursor mode, a model panel, or extra test infrastructure. Clear tasks do not need an additional framing interview.
