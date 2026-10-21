---
name: swarm
description: Coordinate explicitly requested parallel coverage across independent
  slices and return one verified result.
disable-model-invocation: true
---

# Coordinate parallel coverage

1. Define the shared goal, done condition, and whether work is partitioned coverage, a race, or a comparison. Keep the worker count proportionate to real independent work.
2. State file or artifact ownership before starting. Give each child its slice, relevant context, permitted models, verification target, and exclusions. Verification and measurement briefs name the exact commit SHAs; measurements also name the sampling method and order. Use T3/native delegated tasks; retain task IDs.
3. Track active children without duplicating work. Inspect returned artifacts and reconcile overlapping findings. Require PASS, ISSUES, or BLOCKED with evidence, including the specified SHAs and method. A missing or incomplete result is a coverage gap, not a pass. A child summary is evidence to check, not proof of completion.
4. For a race, accept the first candidate only after its required checks pass; stop unwanted remaining tasks through their actual task controls.
5. Integrate the needed outputs, verify the shared outcome, and report remaining uncertainty.

Use one agent when one pass is sufficient. Cloud execution, worktrees, new top-level threads, commits, and PRs are used only when the task needs and authorizes them.
